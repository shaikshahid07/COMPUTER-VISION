import cv2
import os
import numpy as np

# Input image path
input_path = "input/exp1E.png"

# Output folder
output_folder = "output"

# Create output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Read the image
img = cv2.imread(input_path)

# Create kernel for erosion
kernel = np.ones((5,5), np.uint8)

# Apply erosion
eroded = cv2.erode(img, kernel, iterations=1)

# Save the output image
output_path = os.path.join(output_folder, "exp1E_Erosion.jpg")
cv2.imwrite(output_path, eroded)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Eroded Image", eroded)

cv2.waitKey(0)
cv2.destroyAllWindows()