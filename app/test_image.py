from app.services.image_service import process_image
from pathlib import Path

image_folder = Path("app/uploads")

images = list(image_folder.glob("*"))

if not images:
    print("No images found!")
else:
    result = process_image(str(images[0]))
    print(result)