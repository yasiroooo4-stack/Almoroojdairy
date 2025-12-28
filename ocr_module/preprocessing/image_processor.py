import cv2
from typing import Any


def preprocess_image(path: str) -> Any:
    """Basic grayscale preprocessing placeholder."""
    image = cv2.imread(path)
    if image is None:
        raise FileNotFoundError(f"Image not found at {path}")
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
