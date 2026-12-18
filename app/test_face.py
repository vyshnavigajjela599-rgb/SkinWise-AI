
from pathlib import Path
from app.services.face_detection import detect_face

image_folder = Path("app/uploads")

images = list(image_folder.glob("*"))

if not images:
    print("No images found!")
else:
    result = detect_face(str(images[0]))
    print(result)
