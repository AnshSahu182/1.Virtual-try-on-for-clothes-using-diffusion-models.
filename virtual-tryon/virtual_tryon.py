import cv2
import numpy as np

def change_shirt_color(image_path, output_path, new_color=(178,34,34)):
    """
    Change shirt color in an image (basic demo).
    new_color is in BGR format (default: red).
    """
    # Load image
    img = cv2.imread(image_path)

    # Convert to HSV (better for color segmentation)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)

    # Define range for "white/grey shirt" (adjust if needed)
    lower = np.array([0, 0, 150])    # light grey/white lower bound
    upper = np.array([180, 50, 255]) # light grey/white upper bound

    # Create mask of shirt area
    mask = cv2.inRange(hsv, lower, upper)

    # Apply new color only on mask
    img[mask > 0] = new_color

    # Save result
    cv2.imwrite(output_path, img)
    print(f"✅ New shirt saved at {output_path}")

# Run
if __name__ == "__main__":
    change_shirt_color("person.jpg", "output.png", new_color=(178,34,34))  # Blue shirt
