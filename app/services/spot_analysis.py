
import cv2


def detect_spots(image_path: str, face_coordinates: list):

    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image")

    if not face_coordinates:
        raise ValueError("No face detected")

    face = face_coordinates[0]

    x, y = face["x"], face["y"]
    w, h = face["width"], face["height"]

    face_image = image[y:y+h, x:x+w]

    gray = cv2.cvtColor(face_image, cv2.COLOR_BGR2GRAY)

    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    _, threshold = cv2.threshold(
        blurred, 0, 255,
        cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU
    )

    contours, _ = cv2.findContours(
        threshold,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    spots = []

    for contour in contours:
        area = cv2.contourArea(contour)

        if 10 < area < 300:
            spots.append({
                "area": round(float(area), 2)
            })

    return {
        "analysis_status": "completed",
        "spot_like_regions_count": len(spots),
        "regions": spots
    }
