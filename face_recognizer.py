"""
face_recognizer.py

Handles registered-face loading and face recognition using
OpenCV's built-in LBPH (Local Binary Patterns Histograms) face
recognizer. This approach relies only on opencv-contrib-python
and avoids external/cloud services or heavyweight dependencies
that are difficult to install on Windows (e.g. dlib).

Face registration is done simply by placing one or more images
of a person inside:

    faces/<PersonName>/<image>.jpg

No code changes are required to register a new person.
"""

import os
import cv2
import numpy as np

import config
from face_detector import FaceDetector


class FaceRecognizer:
    """Loads registered faces, trains an LBPH model, and recognizes faces."""

    SUPPORTED_EXTENSIONS = (".jpg", ".jpeg", ".png", ".bmp")

    def __init__(self, faces_dir: str = config.FACES_DIR):
        self.faces_dir = faces_dir
        self.detector = FaceDetector()

        # cv2.face requires opencv-contrib-python (see requirements.txt)
        if not hasattr(cv2, "face"):
            raise RuntimeError(
                "cv2.face module not found. Install 'opencv-contrib-python' "
                "instead of (or alongside) 'opencv-python'. See README.md."
            )

        self.recognizer = cv2.face.LBPHFaceRecognizer_create()

        self.label_to_name = {}     # int label -> person name
        self.is_trained = False
        self.registered_count = 0

    def load_and_train(self):
        """
        Scans faces_dir for per-person subfolders, extracts a face
        from each image, and trains the LBPH recognizer.

        Returns:
            int: number of registered people successfully trained.
        """
        if not os.path.isdir(self.faces_dir):
            os.makedirs(self.faces_dir, exist_ok=True)

        samples = []
        labels = []
        label_id = 0
        self.label_to_name = {}

        person_names = sorted(
            name for name in os.listdir(self.faces_dir)
            if os.path.isdir(os.path.join(self.faces_dir, name))
        )

        for person_name in person_names:
            person_dir = os.path.join(self.faces_dir, person_name)
            image_files = [
                f for f in os.listdir(person_dir)
                if f.lower().endswith(self.SUPPORTED_EXTENSIONS)
            ]

            face_found_for_person = False

            for image_file in image_files:
                image_path = os.path.join(person_dir, image_file)
                image = cv2.imread(image_path)

                if image is None:
                    continue  # skip unreadable/corrupt image files

                gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
                faces = self.detector.detect_faces(image)

                if len(faces) == 0:
                    continue  # no face found in this registration photo

                # Use the largest detected face in the registration photo
                x, y, w, h = max(faces, key=lambda f: f[2] * f[3])
                face_crop = gray[y:y + h, x:x + w]
                face_crop = cv2.resize(face_crop, config.TRAINING_IMAGE_SIZE)

                samples.append(face_crop)
                labels.append(label_id)
                face_found_for_person = True

            if face_found_for_person:
                self.label_to_name[label_id] = person_name
                label_id += 1

        if samples:
            self.recognizer.train(samples, np.array(labels))
            self.is_trained = True

        self.registered_count = len(self.label_to_name)
        return self.registered_count

    def recognize(self, gray_frame, box):
        """
        Recognizes a single face given a full grayscale frame and a
        bounding box (x, y, w, h).

        Returns:
            tuple[str, float, bool]: (name, confidence, is_known)
            - name is "Unknown Person" when no confident match is found
            - confidence is the raw LBPH distance (lower = better match)
            - is_known indicates whether the match passed the threshold
        """
        if not self.is_trained:
            return "Unknown Person", 0.0, False

        x, y, w, h = box
        face_crop = gray_frame[y:y + h, x:x + w]

        if face_crop.size == 0:
            return "Unknown Person", 0.0, False

        face_crop = cv2.resize(face_crop, config.TRAINING_IMAGE_SIZE)

        label_id, confidence = self.recognizer.predict(face_crop)

        # LBPH: lower confidence value = better/closer match
        if confidence <= config.RECOGNITION_CONFIDENCE_THRESHOLD:
            name = self.label_to_name.get(label_id, "Unknown Person")
            return name, confidence, True

        return "Unknown Person", confidence, False
