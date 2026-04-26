import cv2
import matplotlib.pyplot as plt
import numpy as np

image = cv2.imread('/Users/hethaksh/Desktop/python course/Tracking/luffy')
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
plt.imshow(image_rgb)
plt.title("Luffy image")
plt.show()

(h, w) = image.shape[:2]
the_center = (h//2, w//2)
X = cv2.getRotationMatrix2D(the_center, 90, 1.0)
rotating = cv2.warpAffine(image_rgb, X, (w, h) )

rotated_rgb = cv2.cvtColor(rotating, cv2.COLOR_BGR2RGB)
plt.imshow(rotated_rgb)
plt.title("Rotated image")
plt.show()

brightness_matrix = np.ones(image.shape, dtype="uint8") * 45
brighter = cv2.add(rotated_rgb, brightness_matrix)

brighter_rgb = cv2.cvtColor(brighter, cv2.COLOR_BGR2RGB)
plt.imshow(brighter_rgb)
plt.title("Brighter image")
plt.show()

image_cropped = image_rgb[300:500, 200:400]
cropped_rgb = cv2.cvtColor(image_cropped, cv2.COLOR_BGR2RGB)
plt.imshow(cropped_rgb)
plt.title("Cropped region")
plt.show()