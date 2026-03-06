import cv2
import os

# Input image path
input_path = "input/exp1c.png"

# Output folder
output_folder = "output"

# Create output folder if it doesn't exist
if not os.path.exists(output_folder):
    os.makedirs(output_folder)

# Read the image
img = cv2.imread(input_path)

# Check if image was loaded successfully
if img is None:
    print(f"Error: Could not load image from {input_path}")
    print("Please check if the file exists and is a valid image file.")
    exit()

# Convert to grayscale (recommended before edge detection)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Apply Canny Edge Detection
edges = cv2.Canny(gray, 100, 200)

# Save the output image
output_path = os.path.join(output_folder, "exp-1C_CannyEdge.jpg")
cv2.imwrite(output_path, edges)

# Display images
cv2.imshow("Original Image", img)
cv2.imshow("Canny Edge Image", edges)

cv2.waitKey(0)
cv2.destroyAllWindows()