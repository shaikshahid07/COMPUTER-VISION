import cv2
import os

# Input image path
input_path = "input/exp1b.png"

# Output folder
output_folder = "output"

# Create output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Read the image
img = cv2.imread(input_path)

# Apply Gaussian Blur
blur = cv2.GaussianBlur(img, (15, 15), 0)

# Save the output image
output_path = os.path.join(output_folder, "exp1B_GaussianBlur.jpg")
cv2.imwrite(output_path, blur)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Gaussian Blur Image", blur)

cv2.waitKey(0)
cv2.destroyAllWindows()