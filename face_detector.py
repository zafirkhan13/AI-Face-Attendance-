"""
face_detector.py

Handles real-time face detection using OpenCV's Haar Cascade
classifier. Detection is fully local — no network calls, no
cloud APIs.
"""

import os
import cv2

import config


class FaceDetector:
    """Wraps an OpenCV Haar Cascade classifier for face detection."""

    def __init__(self, cascade_path: str = config.HAAR_CASCADE_PATH):
        self.cascade_path = cascade_path
        self._cascade = self._load_cascade()

    def _load_cascade(self) -> cv2.CascadeClassifier:
        """
        Loads the Haar Cascade classifier. Falls back to the copy
        bundled with the installed OpenCV package if a local copy
        is not found in assets/.
        """
        path = self.cascade_path

        if not os.path.exists(path):
            # Fall back to the cascade file that ships inside the
            # opencv-python package itself.
            bundled_path = os.path.join(
                cv2.data.haarcascades, "haarcascade_frontalface_default.xml"
            )
            if os.path.exists(bundled_path):
                path = bundled_path
            else:
                raise FileNotFoundError(
                    "Could not locate haarcascade_frontalface_default.xml. "
                    "Ensure OpenCV is installed correctly or place the file "
                    f"in {config.ASSETS_DIR}."
                )

        cascade = cv2.CascadeClassifier(path)
        if cascade.empty():
            raise RuntimeError(f"Failed to load Haar Cascade from: {path}")

        return cascade

    def detect_faces(self, frame):
        """
        Detects faces in a BGR frame.

        Returns:
            list[tuple[int, int, int, int]]: list of (x, y, w, h)
            bounding boxes, one per detected face.
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        gray = cv2.equalizeHist(gray)  # improves detection in uneven lighting

        faces = self._cascade.detectMultiScale(
            gray,
            scaleFactor=config.DETECTION_SCALE_FACTOR,
            minNeighbors=config.DETECTION_MIN_NEIGHBORS,
            minSize=config.DETECTION_MIN_SIZE,
        )

        return [tuple(face) for face in faces]
