from pathlib import Path

from app.services.skin_analysis import analyze_skin
from app.services.face_detection import detect_face

image_folder = Path("app/uploads")
images = list(image_folder.glob("*"))

if not images:
    print("No images found!")

else:
    image_path = str(images[0])

    # First detect the face
    face_result = detect_face(image_path)

    # Then pass face coordinates to skin analysis
    result = analyze_skin(
        image_path,
        face_result["face_coordinates"]
    )

    print("Skin Analysis Result:")
    print(result)