
from pathlib import Path
from app.services.face_detection import detect_face
from app.services.redness_analysis import calculate_redness
import cv2


image_folder = Path("app/uploads")
images = list(image_folder.glob("*"))

if not images:
    print("No images found!")

else:
    image_path = str(images[0])

    # Detect face
    face_result = detect_face(image_path)

    if not face_result["face_detected"]:
        print("No face detected!")

    else:
        image = cv2.imread(image_path)

        face = face_result["face_coordinates"][0]

        x, y = face["x"], face["y"]
        w, h = face["width"], face["height"]

        face_image = image[y:y+h, x:x+w]

        face_height, face_width = face_image.shape[:2]

        # Divide face into regions
        forehead = face_image[
            0:int(face_height * 0.35),
            int(face_width * 0.20):int(face_width * 0.80)
        ]

        left_cheek = face_image[
            int(face_height * 0.35):int(face_height * 0.75),
            0:int(face_width * 0.50)
        ]

        right_cheek = face_image[
            int(face_height * 0.35):int(face_height * 0.75),
            int(face_width * 0.50):face_width
        ]

        # Calculate redness indicators
        results = {
            "forehead": calculate_redness(forehead),
            "left_cheek": calculate_redness(left_cheek),
            "right_cheek": calculate_redness(right_cheek)
        }

        print("Regional Redness Analysis:")
        print(results)
