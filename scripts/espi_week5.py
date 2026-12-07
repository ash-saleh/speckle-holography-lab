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
"""

"""
before = load_gray("data/2026-12-3/baseline.bmp")
after = load_gray("data/2026-12-3/70deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("70 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")
plt.savefig("data/2026-12-1/extended_70deg.png")

after = load_gray("data/2026-12-3/75deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("75 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_75deg.png")


after = load_gray("data/2026-12-3/80deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("80 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_80deg.png")


after = load_gray("data/2026-12-3/85deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("85 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_85deg.png")


after = load_gray("data/2026-12-3/90deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("90 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_90deg.png")


after = load_gray("data/2026-12-3/95deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("95 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_95deg.png")


after = load_gray("data/2026-12-3/100deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("100 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_100deg.png")


after = load_gray("data/2026-12-3/105deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("105 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_105deg.png")


after = load_gray("data/2026-12-3/110deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("110 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_110deg.png")


after = load_gray("data/2026-12-3/120deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("120 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_120deg.png")
"""

"""
before = load_gray("data/2026-12-3/baseline2.bmp")
after = load_gray("data/2026-12-3/100deg2.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("100 deg rotation image repeat")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")
plt.savefig("data/2026-12-1/extended_100deg_repeat.png")

after = load_gray("data/2026-12-3/120deg2.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("120 deg rotation image repeat")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_120deg_repeat.png")


after = load_gray("data/2026-12-3/125deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("125 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_125deg.png")


after = load_gray("data/2026-12-3/130deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("130 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_130deg.png")


after = load_gray("data/2026-12-3/135deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("135 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_135deg.png")


after = load_gray("data/2026-12-3/145deg.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("145 deg rotation image")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-1/extended_145deg.png")

"""
"""
before = load_gray("data/2026-12-3/extra/3mm_baseline.bmp")
after = load_gray("data/2026-12-3/extra/3mm_30.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("3mm aperture 30 deg rotation")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")
plt.savefig("data/2026-12-3/3mm_30deg.png")

after = load_gray("data/2026-12-3/extra/3mm_55.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("3mm aperture 55 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/3mm_55.png")


after = load_gray("data/2026-12-3/extra/3mm_100.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("3mm aperture 100 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/3mm_100deg.png")


after = load_gray("data/2026-12-3/extra/3mm_145.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("3mm aperture 145 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/3mm_145deg.png")
"""


before = load_gray("data/2026-12-3/extra/6mm_baseline.bmp")
after = load_gray("data/2026-12-3/extra/6mm_30.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("6mm aperture 30 deg rotation")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")
plt.savefig("data/2026-12-3/3mm_30deg.png")

after = load_gray("data/2026-12-3/extra/6mm_55.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("6mm aperture 55 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/6mm_100.png")

after = load_gray("data/2026-12-3/extra/6mm_100.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("6mm aperture 100 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/6mm_100.png")


after = load_gray("data/2026-12-3/extra/6mm_145.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("6mm aperture 145 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/6mm_145.png")

before = load_gray("data/2026-12-3/extra/9mm_baseline.bmp")
after = load_gray("data/2026-12-3/extra/9mm_30.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("9mm aperture 30 deg rotation")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")
plt.savefig("data/2026-12-3/9mm_30deg.png")

after = load_gray("data/2026-12-3/extra/9mm_55.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("9mm aperture 55 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/9mm_55.png")


after = load_gray("data/2026-12-3/extra/9mm_100.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("9mm aperture 100 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/9mm_100.png")


after = load_gray("data/2026-12-3/extra/9mm_145.bmp")

difference = difference_image(before, after)
vmax = np.percentile(difference, 99)
# print("The ratio of the means is ", difference.mean() / before.mean())

fig, axes = plt.subplots(1, 3)
image = axes[0].imshow(before, cmap="gray")
axes[0].set_title("Baseline")
image1 = axes[1].imshow(after, cmap="gray")
axes[1].set_title("9mm aperture 145 deg")
image2 = axes[2].imshow(difference, vmax=vmax, vmin=0, cmap="gray")
axes[2].set_title("Difference image ")

plt.savefig("data/2026-12-3/extra/9mm_145.png")

plt.show()
