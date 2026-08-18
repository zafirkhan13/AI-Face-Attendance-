"""
config.py

Central configuration file for the Face Attendance System.
Edit the values below to change camera settings, recognition
behaviour, UI appearance, and file locations without touching
any other module.
"""

import os

# ---------------------------------------------------------------------------
# Base paths
# ---------------------------------------------------------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FACES_DIR = os.path.join(BASE_DIR, "faces")
ATTENDANCE_DIR = os.path.join(BASE_DIR, "attendance")
ATTENDANCE_FILE = os.path.join(ATTENDANCE_DIR, "attendance.csv")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")

HAAR_CASCADE_PATH = os.path.join(ASSETS_DIR, "haarcascade_frontalface_default.xml")

# ---------------------------------------------------------------------------
# Camera settings
# ---------------------------------------------------------------------------
CAMERA_INDEX = 0            # Change if you have multiple webcams (0, 1, 2 ...)
CAMERA_WIDTH = 960
CAMERA_HEIGHT = 720
CAMERA_FPS = 30

# ---------------------------------------------------------------------------
# Face detection settings (Haar Cascade)
# ---------------------------------------------------------------------------
DETECTION_SCALE_FACTOR = 1.1
DETECTION_MIN_NEIGHBORS = 5
DETECTION_MIN_SIZE = (80, 80)

# ---------------------------------------------------------------------------
# Face recognition settings (LBPH)
# ---------------------------------------------------------------------------
# Lower LBPH distance = more confident match.
# A face with a distance ABOVE this threshold is treated as "Unknown".
RECOGNITION_CONFIDENCE_THRESHOLD = 70

# Number of face samples generated per training image (simple augmentation
# via resizing) to make LBPH training slightly more robust on a single
# reference photo per person.
TRAINING_IMAGE_SIZE = (200, 200)

# ---------------------------------------------------------------------------
# Attendance settings
# ---------------------------------------------------------------------------
DATE_FORMAT = "%d-%m-%Y"
TIME_FORMAT = "%H:%M:%S"
ATTENDANCE_STATUS = "Present"
CSV_COLUMNS = ["Name", "Date", "Time", "Status"]

# ---------------------------------------------------------------------------
# UI settings
# ---------------------------------------------------------------------------
APP_TITLE = "FACE ATTENDANCE SYSTEM"

# Colors are in BGR format (OpenCV convention), chosen for a clean,
# professional dark theme (no neon / no heavy glow).
COLOR_BACKGROUND_PANEL = (30, 30, 30)      # dark grey panel
COLOR_TEXT_PRIMARY = (235, 235, 235)       # near-white
COLOR_TEXT_SECONDARY = (160, 160, 160)     # muted grey
COLOR_KNOWN_BOX = (80, 200, 120)           # muted green
COLOR_UNKNOWN_BOX = (60, 60, 220)          # muted red
COLOR_ACCENT = (200, 160, 60)              # muted blue-gold accent
COLOR_STATUS_ONLINE = (80, 200, 120)
COLOR_STATUS_OFFLINE = (60, 60, 220)

FONT = "FONT_HERSHEY_SIMPLEX"              # resolved via cv2 in main.py
PANEL_HEIGHT = 150                         # height in px of bottom info panel

EXIT_KEY = "q"

# ---------------------------------------------------------------------------
# Author information (do not remove — displayed in UI / README)
# ---------------------------------------------------------------------------
AUTHOR_NAME = "Zafir Khan"
AUTHOR_EMAIL = "2008zafirkhan@gmail.com"
AUTHOR_LINKEDIN = "https://www.linkedin.com/in/zafir-khan-0b2098423/"
