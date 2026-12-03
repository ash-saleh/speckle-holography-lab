import matplotlib.pyplot as plt
import numpy as np

from speckle.espi import difference_image
from speckle.image_io import load_gray

"""
before = load_gray("data/2026-12-1/First.bmp")
after = load_gray("data/2026-12-1/Second15.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("Second Baseline image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image (baselines)")


after = load_gray("data/2026-12-1/Third30.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("Second Baseline image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image (baselines)")


after = load_gray("data/2026-12-1/Fourth60.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("Second Baseline image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image (baselines)") """

"""
### Qualitative measurement
before = load_gray("data/2026-12-1/R1.bmp")
after = load_gray("data/2026-12-1/R2.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("10 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

after = load_gray("data/2026-12-1/R3.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("15 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")


after = load_gray("data/2026-12-1/R4.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("20 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")


after = load_gray("data/2026-12-1/R5.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("25 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")


after = load_gray("data/2026-12-1/R6.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("30 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")


after = load_gray("data/2026-12-1/R7.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("35 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")


after = load_gray("data/2026-12-1/R8.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("40 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

after = load_gray("data/2026-12-1/R9.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("45 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")
"""
# Repeat measurements
"""
before = load_gray("data/2026-12-1/R1a.bmp")
after = load_gray("data/2026-12-1/R2a.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("20 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")


after = load_gray("data/2026-12-1/R3a.bmp")
difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("30 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")


after = load_gray("data/2026-12-1/R4a.bmp")
difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("40 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")


"""

# 40 - 50 deg series
"""
before = load_gray("data/2026-12-1/f1.bmp")
after = load_gray("data/2026-12-1/f2.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("40 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")
plt.savefig("data/2026-12-1/1.png")

after = load_gray("data/2026-12-1/f3.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("41 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/2.png")

after = load_gray("data/2026-12-1/f4.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("43 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/3.png")

after = load_gray("data/2026-12-1/f5.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("44 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/4.png")

after = load_gray("data/2026-12-1/f6.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("45 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/5.png")

after = load_gray("data/2026-12-1/f7.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("46 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/6.png")

after = load_gray("data/2026-12-1/f8.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("47 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/7.png")
after = load_gray("data/2026-12-1/f9.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("48 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/8.png")

after = load_gray("data/2026-12-1/f10.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("49 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/9.png")


after = load_gray("data/2026-12-1/f11.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("50 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")



plt.savefig("data/2026-12-1/11.png")
"""

before = load_gray("data/2026-12-1/fr1.bmp")
after = load_gray("data/2026-12-1/fr2.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("51 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")
plt.savefig("data/2026-12-1/fr1.png")

after = load_gray("data/2026-12-1/fr3.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("52 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/fr2.png")

after = load_gray("data/2026-12-1/fr4.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("53 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/fr3.png")

after = load_gray("data/2026-12-1/fr5.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("54 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/fr4.png")

after = load_gray("data/2026-12-1/fr6.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("55 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/fr5.png")


plt.show()
