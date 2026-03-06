import cv2
import os

# Input image path
input_path = "input/exp1a.png"

# Output folder
output_folder = "output"

# Create output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Read the image
img = cv2.imread(input_path)

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Save the output image
output_path = os.path.join(output_folder, "Exp1A-grayscale_image.jpg")
cv2.imwrite(output_path, gray)

# Display images
#cv2.imshow("Original Image", img)
#cv2.imshow("Grayscale Image", gray)

cv2.waitKey(0)
cv2.destroyAllWindows()