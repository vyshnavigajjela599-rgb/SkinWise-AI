
import cv2
from pathlib import Path


def process_image(image_path: str):

    # Read uploaded image
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image")

    # Get image dimensions
    height, width, channels = image.shape

    # Convert image into grayscale
    gray_image = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    return {
        "width": width,
        "height": height,
        "channels": channels,
        "grayscale": True
    }
