
import cv2


def calculate_redness(region):

    # Convert BGR image into RGB
    rgb = cv2.cvtColor(region, cv2.COLOR_BGR2RGB)

    # Extract red, green and blue channels
    red = rgb[:, :, 0].astype(float)
    green = rgb[:, :, 1].astype(float)
    blue = rgb[:, :, 2].astype(float)

    # Calculate average channel values
    average_red = red.mean()
    average_green = green.mean()
    average_blue = blue.mean()

    # Calculate experimental redness indicator
    redness_score = float(average_red / (
        average_red + average_green + average_blue + 1e-6)
    )

    return {
        "average_red": round(float(average_red), 2),
        "average_green": round(float(average_green), 2),
        "average_blue": round(float(average_blue), 2),
        "redness_indicator": round(redness_score, 4)
    }
