#!/usr/bin/env python3
"""Live ESPI reference subtraction. Python 3 + numpy + opencv-python.
Run: python live_espi.py --camera 1   (Windows uses DirectShow by default)
Demo: python live_espi.py --reference baseline.bmp --image displaced.bmp
"""
import argparse
import os
import time
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np

WINDOW = 'Live ESPI - click here for keyboard controls'


def gray(frame):
    if frame.ndim == 3:
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    if frame.dtype != np.uint8:
        raise ValueError(f'Expected 8-bit camera frames, got {frame.dtype}')
    return frame


def difference(ref, frame):
    # absdiff avoids unsigned integer subtraction wraparound.
    return cv2.absdiff(ref, frame)


def enhanced(diff, gain, sigma):
    image = diff.astype(np.float32)
    if sigma > 0:
        image = cv2.GaussianBlur(image, (0, 0), sigma)
    return np.clip(image * gain, 0, 255).astype(np.uint8)


def save_pair(folder, ref, frame, raw_diff, view):
    stamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
    target = Path(folder) / stamp
    target.mkdir(parents=True, exist_ok=True)
    for name, img in [('reference.bmp', ref), ('current.bmp', frame),
                      ('difference.bmp', raw_diff), ('display.png', view)]:
        if not cv2.imwrite(str(target / name), img):
            raise OSError(f'Could not save {name}')
    print('Saved:', target.resolve(), flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--camera', type=int, default=0)
    parser.add_argument('--backend', choices=['auto', 'dshow', 'msmf', 'v4l2'], default='auto')
    parser.add_argument('--reference', help='Offline test: reference BMP')
    parser.add_argument('--image', help='Offline test: displaced BMP')
    parser.add_argument('--out', default='espi_captures')
    args = parser.parse_args()
    offline = bool(args.reference or args.image)
    if offline and not (args.reference and args.image):
        parser.error('Supply both --reference and --image for offline testing')
    cap = None
    ref = None
    if offline:
        ref = cv2.imread(args.reference, cv2.IMREAD_GRAYSCALE)
        still = cv2.imread(args.image, cv2.IMREAD_GRAYSCALE)
        if ref is None or still is None or ref.shape != still.shape:
            parser.error('Cannot read both images, or their dimensions differ')
    else:
        backends = {'dshow': cv2.CAP_DSHOW, 'msmf': cv2.CAP_MSMF,
                    'v4l2': cv2.CAP_V4L2}
        backend = backends.get(args.backend, cv2.CAP_DSHOW if os.name == 'nt' else cv2.CAP_ANY)
        cap = cv2.VideoCapture(args.camera, backend)
        if not cap.isOpened():
            cap.release()
            raise SystemExit('Cannot open camera. Close IC Capture and try --camera 1 or --backend msmf (Windows).')
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 960)
        cap.set(cv2.CAP_PROP_FPS, 25)
        # Do not guess vendor-specific exposure/gain values.
        print('Camera opened:', cap.getBackendName(), flush=True)
    print('B/Space: freeze reference | P: camera properties | S: save | V: cycle views | R: clear | Q/Esc: quit', flush=True)
    cv2.namedWindow(WINDOW, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(WINDOW, 1100, 700)
    cv2.createTrackbar('Display gain x10', WINDOW, 40, 200, lambda _: None)
    cv2.createTrackbar('Blur sigma x10', WINDOW, 12, 50, lambda _: None)
    mode = 0  # side-by-side, then difference only, then raw camera
    n = 0
    last = time.perf_counter()
    fps = 0.0
    try:
        while True:
            if offline:
                frame = still
            else:
                ok, captured = cap.read()
                if not ok or captured is None:
                    print('Camera returned no frame. Try another backend or camera index.', flush=True)
                    break
                frame = gray(captured)
            if ref is not None and ref.shape != frame.shape:
                ref = None
                print('Frame size changed: take a new reference.', flush=True)
            raw = difference(ref, frame) if ref is not None else np.zeros_like(frame)
            gain = max(1, cv2.getTrackbarPos('Display gain x10', WINDOW)) / 10
            sigma = cv2.getTrackbarPos('Blur sigma x10', WINDOW) / 10
            view = enhanced(raw, gain, sigma)
            if mode == 0:
                # Resize display only, never the saved frames or subtraction.
                w = min(480, frame.shape[1])
                h = round(frame.shape[0] * w / frame.shape[1])
                parts = []
                for title, img in [('REFERENCE', ref if ref is not None else np.zeros_like(frame)), ('LIVE', frame), ('ABS DIFFERENCE', view)]:
                    panel = cv2.resize(img, (w, h), interpolation=cv2.INTER_AREA)
                    panel = cv2.copyMakeBorder(panel, 29, 0, 0, 0, cv2.BORDER_CONSTANT, value=0)
                    cv2.putText(panel, title, (8, 21), cv2.FONT_HERSHEY_SIMPLEX, .56, 255, 1, cv2.LINE_AA)
                    parts.append(panel)
                display = np.hstack(parts)
            else:
                display = (view if mode == 1 else frame).copy()
            n += 1
            elapsed = time.perf_counter() - last
            if elapsed >= 1:
                fps = n / elapsed
                last, n = time.perf_counter(), 0
            status = 'Reference locked' if ref is not None else 'Press B to freeze baseline'
            if not offline:
                status += f' | {frame.shape[1]}x{frame.shape[0]} | {fps:.1f} fps'
            display = cv2.copyMakeBorder(display, 0, 55, 0, 0, cv2.BORDER_CONSTANT, value=0)
            y = display.shape[0]
            cv2.putText(display, status, (8, y-32), cv2.FONT_HERSHEY_SIMPLEX, .55, 255, 1, cv2.LINE_AA)
            cv2.putText(display, 'B baseline  S save  V view  P properties  R reset  Q quit', (8, y-10), cv2.FONT_HERSHEY_SIMPLEX, .47, 200, 1, cv2.LINE_AA)
            cv2.imshow(WINDOW, display)
            key = cv2.waitKey(20 if offline else 1) & 0xff
            if key in (27, ord('q')) or cv2.getWindowProperty(WINDOW, cv2.WND_PROP_VISIBLE) < 1:
                break
            if key in (ord('b'), 32):
                ref = frame.copy()
                print('Reference captured.', flush=True)
            elif key == ord('r'):
                ref = None
            elif key == ord('v'):
                mode = (mode + 1) % 3
            elif key == ord('s'):
                if ref is not None:
                    save_pair(args.out, ref, frame, raw, view)
                else:
                    print('Take a baseline first.', flush=True)
            elif key == ord('p') and cap is not None:
                # DirectShow may expose its native camera properties dialog.
                supported = cap.set(cv2.CAP_PROP_SETTINGS, 1)
                print('Camera properties requested:', supported, 'Verify manual exposure/gain in the driver.', flush=True)
                ref = None  # settings may have changed
    finally:
        if cap is not None:
            cap.release()
        cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
