
from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import uuid
import cv2

from app.services.image_service import process_image
from app.services.face_detection import detect_face
from app.services.skin_analysis import analyze_skin
from app.services.redness_analysis import calculate_redness
from app.services.spot_analysis import detect_spots

router = APIRouter(
    prefix="/image",
    tags=["Skin Image Analysis"]
)

UPLOAD_DIR = Path("app/uploads")
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}


@router.post("/upload")
async def upload_image(file: UploadFile = File(...)):

    # Step 1: Check file extension
    extension = Path(file.filename or "").suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only JPG, JPEG and PNG images are allowed"
        )

    # Step 2: Read uploaded image
    image_data = await file.read()

    if not image_data:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file is empty"
        )

    # Step 3: Check image size
    if len(image_data) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=400,
            detail="Image size must be less than 5 MB"
        )

    # Step 4: Generate unique filename
    filename = f"{uuid.uuid4().hex}{extension}"
    file_path = UPLOAD_DIR / filename

    # Step 5: Save image
    with open(file_path, "wb") as image_file:
        image_file.write(image_data)

    # Step 6: Process image
    try:
        result = process_image(str(file_path))

        face_result = detect_face(str(file_path))

        if not face_result["face_detected"]:
            raise HTTPException(
                status_code=400,
                detail="No face detected in the uploaded image"
            )

        skin_result = analyze_skin(
            str(file_path),
            face_result["face_coordinates"]
        )

        # Step 7: Crop face for redness analysis
        face = face_result["face_coordinates"][0]

        image = cv2.imread(str(file_path))

        x, y = face["x"], face["y"]
        w, h = face["width"], face["height"]

        face_image = image[y:y+h, x:x+w]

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

        redness_result = {
            "forehead": calculate_redness(forehead),
            "left_cheek": calculate_redness(left_cheek),
            "right_cheek": calculate_redness(right_cheek)
        }
        spot_result = detect_spots(
    str(file_path),
    face_result["face_coordinates"]
)

    except HTTPException:
        file_path.unlink(missing_ok=True)
        raise

    except (ValueError, TypeError, cv2.error):
        file_path.unlink(missing_ok=True)

        raise HTTPException(
            status_code=400,
            detail="Unable to process the uploaded image"
        )

    # Step 8: Return response
    return {
        "message": "Image uploaded and processed successfully",
        "filename": filename,
        "image_details": result,
        "face_detection": face_result,
        "skin_analysis": skin_result,
        "redness_analysis": redness_result,
        "spot_analysis":spot_result
    }
