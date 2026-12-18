
from pathlib import Path
from app.services.face_detection import detect_face
from app.services.spot_analysis import detect_spots

images = list(Path("app/uploads").glob("*"))

if images:
    image_path = str(images[0])

    face_result = detect_face(image_path)

    result = detect_spots(
        image_path,
        face_result["face_coordinates"]
    )

    print("Spot Analysis Result:")
    print(result)
else:
    print("No images found!")
