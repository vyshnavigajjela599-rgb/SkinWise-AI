
import cv2


def detect_face(image_path: str):

    # Step 1: Load the image
    image = cv2.imread(image_path)

    if image is None:
        raise ValueError("Unable to read image")

    # Step 2: Convert image to grayscale
    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    # Step 3: Load Haar Cascade face detector
    cascade_path = (
        cv2.data.haarcascades
        + "haarcascade_frontalface_default.xml"
    )

    face_detector = cv2.CascadeClassifier(cascade_path)

    if face_detector.empty():
        raise RuntimeError("Face detector could not be loaded")

    # Step 4: Detect faces
    faces = face_detector.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    # Step 5: Return face details
    return {
        "face_detected": len(faces) > 0,
        "total_faces": len(faces),
        "face_coordinates": [
            {
                "x": int(x),
                "y": int(y),
                "width": int(w),
                "height": int(h)
            }
            for (x, y, w, h) in faces
        ]
    }
