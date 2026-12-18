
import cv2


def calculate_region_values(region):

    hsv = cv2.cvtColor(region, cv2.COLOR_BGR2HSV)
    average = cv2.mean(hsv)

    return {
        "average_hue": round(average[0], 2),
        "average_saturation": round(average[1], 2),
        "average_brightness": round(average[2], 2)
    }


def analyze_skin(image_path: str, face_coordinates: list):

    # Step 1: Read image
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image")

    # Step 2: Check face coordinates
    if not face_coordinates:
        raise ValueError("No face detected")

    face = face_coordinates[0]

    x = face["x"]
    y = face["y"]
    width = face["width"]
    height = face["height"]

    # Step 3: Crop face
    face_image = image[y:y + height, x:x + width]

    if face_image.size == 0:
        raise ValueError("Invalid face region")

    # Step 4: Divide face into regions
    face_height, face_width = face_image.shape[:2]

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

    # Step 5: Calculate regional measurements
    forehead_result = calculate_region_values(forehead)
    left_cheek_result = calculate_region_values(left_cheek)
    right_cheek_result = calculate_region_values(right_cheek)

    # Step 6: Return results
    return {
        "analysis_status": "completed",
        "region_analyzed": "face",
        "regional_analysis": {
            "forehead": forehead_result,
            "left_cheek": left_cheek_result,
            "right_cheek": right_cheek_result
        }
    }
