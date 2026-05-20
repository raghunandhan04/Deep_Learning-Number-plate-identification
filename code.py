import cv2
import os
import easyocr

# Set the folder path where your images are located
folder_path = r'C:\Users\raghu\Downloads\dataset\images'

# Specify the image you want to display (ensure the extension is correct)
image_name = 'Cars1.png'  # Change this to any image you want to load
image_path = os.path.join(folder_path, image_name)  # Combine the folder path and image name

# Check if the image exists
if not os.path.exists(image_path):
    print(f"Error: Image {image_name} does not exist at the path: {image_path}")
else:
    print(f"Image {image_name} exists at: {image_path}")

    # Load the image using OpenCV
    image = cv2.imread(image_path)

    # Check if the image is loaded properly
    if image is None:
        print(f"Error: Could not load image from {image_path}")
    else:
        # If image loaded successfully, print its shape
        print(f"Image loaded successfully! Image shape: {image.shape}")

        # Convert the image to grayscale
        gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

        # Apply Gaussian Blur to reduce noise
        blurred_image = cv2.GaussianBlur(gray_image, (5, 5), 0)

        # Apply adaptive thresholding for better binary image creation
        binary_image = cv2.adaptiveThreshold(blurred_image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                            cv2.THRESH_BINARY, 11, 2)

        # Print binary image shape for debugging
        print("Binary image shape:", binary_image.shape)

        # Initialize the EasyOCR reader for English
        reader = easyocr.Reader(['en'])

        # Use EasyOCR to detect text from the binary image
        plate_text = reader.readtext(binary_image, detail=0)  # detail=0 returns just the text

        # Print the detected license plate text
        print("Detected License Plate Text:", plate_text)