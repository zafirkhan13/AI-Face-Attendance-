# Face Attendance System

A real-time, fully local Windows application that uses a webcam,
OpenCV, and a local face-recognition model to recognize registered
faces and automatically mark attendance with the person's name,
date, and time.

Built as a college Artificial Intelligence / Computer Vision project.

---

## 1. Project Overview

Face Attendance System is a desktop application that opens your
webcam, detects faces in real time, recognizes people who have been
previously registered, and automatically records their attendance
(name, date, time, status) in a local CSV file — with no manual
sign-in required and no cloud services involved.

## 2. Problem Statement

Traditional attendance systems (paper registers, roll calls, manual
sign-in sheets) require manual recording, which can be time-consuming
and is prone to human error such as missed entries, illegible
handwriting, or proxy sign-ins. This project demonstrates an
automated attendance approach where computer vision recognizes
registered faces through a webcam and records their attendance with
the current date and time, without requiring manual data entry.

## 3. Objective

The objective of this project is to develop a real-time,
computer-vision-based attendance system that recognizes registered
individuals through a webcam and automatically records their name,
date, and time in a local attendance file — as a practical
demonstration of face detection and face recognition concepts.

## 4. Features

- Real-time webcam initialization and video capture
- Real-time face detection (Haar Cascade, OpenCV)
- Local face recognition (LBPH, OpenCV) — no cloud APIs
- Registered-person identification with a configurable confidence threshold
- Automatic attendance marking on recognition
- Automatic date recording
- Automatic time recording
- Duplicate-attendance prevention (one entry per person per day)
- Local attendance storage in a CSV file
- Live display of the recognized person's name
- Recognition confidence/status display
- Camera status display
- Attendance status display
- Clean, modern, dark professional UI overlay (not a bare OpenCV window)
- Simple, code-free face registration via folders of images
- Exit via keyboard shortcut
- Error handling for camera and recognition failures

## 5. How the System Works

1. On startup, the application scans the `faces/` directory and
   trains a local face-recognition model on the registered images.
2. The webcam feed opens and each frame is scanned for faces using a
   Haar Cascade face detector.
3. Each detected face is compared against the trained model.
4. If the face matches a registered person within the configured
   confidence threshold, the person is identified and their
   attendance is marked (if not already marked today).
5. If the face does not match any registered person, it is labeled
   `Unknown Person` and no attendance is recorded.
6. A status panel at the bottom of the window shows the recognized
   name, attendance status, current date/time, camera status, and
   counts of registered people and people present today.

## 6. Face Registration

Registration requires no code changes. Create a folder inside
`faces/` named after the person, and place one or more clear photos
of their face inside it:

```
faces/
├── Zafir Khan/
│   └── photo1.jpg
├── Person2/
│   └── photo1.jpg
└── Person3/
    ├── photo1.jpg
    └── photo2.jpg
```

Registered faces are loaded and trained automatically the next time
`main.py` is started. See `faces/README.md` for detailed guidelines.

## 7. Recognition Process

- Each video frame is converted to grayscale and passed through a
  Haar Cascade classifier to detect face regions.
- Each detected face region is compared against the trained LBPH
  (Local Binary Patterns Histograms) model built from the registered
  images.
- The LBPH algorithm produces a distance value for the closest match;
  a lower value indicates a closer match.
- If the distance is at or below `RECOGNITION_CONFIDENCE_THRESHOLD`
  (in `config.py`), the face is accepted as a match to that
  registered person. Otherwise, it is treated as `Unknown Person`.

## 8. Attendance Process

When a registered face is recognized:

1. The system identifies the person's name.
2. It reads the current system date and time.
3. It checks the local attendance CSV for an existing entry for that
   person on that date.
4. If no entry exists for that date, a new attendance record is
   created and appended to the CSV.
5. If an entry already exists for that date, no duplicate record is
   created — the UI shows `ALREADY MARKED` instead.

## 9. Attendance CSV Format

Attendance is stored in `attendance/attendance.csv` with the
following columns:

```
Name,Date,Time,Status
```

Example row:

```
Zafir Khan,18-08-2026,10:45:32,Present
```

The file (and its parent directory) is created automatically the
first time the application runs, if it does not already exist.

## 10. Technologies Used

- **Python 3** — application language
- **OpenCV (opencv-contrib-python)** — webcam capture, Haar Cascade
  face detection, LBPH face recognition, and UI rendering
- **NumPy** — numerical array handling for training data
- **Pandas** — CSV reading/writing for attendance records

All processing runs locally. No paid APIs, cloud services, or
external servers are used.

## 11. Project Structure

```
Zafir-Face-Attendance-System/
├── main.py                 # Application loop and UI rendering
├── face_detector.py         # Face detection (Haar Cascade)
├── face_recognizer.py       # Face registration/loading/recognition (LBPH)
├── attendance_manager.py    # Date, time, CSV records, duplicate prevention
├── config.py                 # All configurable settings
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── faces/
│   └── README.md            # How to register faces
├── attendance/               # attendance.csv is created here at runtime
└── assets/
    └── README.md             # Optional local Haar Cascade file location
```

## 12. Requirements

- Windows 10 or 11
- Python 3.9 – 3.12 (64-bit recommended)
- A working webcam
- Packages listed in `requirements.txt`:
  - `opencv-contrib-python`
  - `numpy`
  - `pandas`

> **Note:** `opencv-contrib-python` is used instead of plain
> `opencv-python` because it includes the `cv2.face` module required
> for LBPH face recognition. Do not install both packages at the
> same time — if you have `opencv-python` installed, uninstall it
> first to avoid conflicts.

## 13. Installation

1. Download and extract the project ZIP.
2. Open the extracted `Zafir-Face-Attendance-System` folder in
   VS Code (or any editor/terminal).
3. (Recommended) Create a virtual environment:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## 14. How to Run

```
python main.py
```

A window titled **FACE ATTENDANCE SYSTEM** will open showing your
webcam feed with the status overlay.

## 15. How to Register Faces

1. Open the `faces/` folder.
2. Create a new folder named after the person (e.g. `faces/John Doe/`).
3. Add one or more clear, front-facing photos of that person into the
   folder.
4. Restart `main.py`. The person will now be recognized automatically.

No code editing is required to register a person.

## 16. How to Use

1. Register at least one person (see above).
2. Run `python main.py`.
3. Sit in front of the webcam so your face is clearly visible.
4. When recognized, your name and `PRESENT` status will appear in
   the panel, and an entry will be added to
   `attendance/attendance.csv`.
5. If a face is not recognized, `Unknown Person` is displayed and no
   attendance is recorded.
6. Press `Q` to close the application.

## 17. Troubleshooting

| Issue | Possible Cause / Fix |
|---|---|
| `Could not open webcam` | Webcam is disconnected, in use by another app, or `CAMERA_INDEX` in `config.py` is wrong — try `0`, `1`, or `2`. |
| `cv2.face module not found` | You have `opencv-python` installed instead of `opencv-contrib-python`. Run `pip uninstall opencv-python` then `pip install opencv-contrib-python`. |
| Everyone shows as `Unknown Person` | No faces registered yet, registration photos have no detectable face, or `RECOGNITION_CONFIDENCE_THRESHOLD` is set too strictly (lower value = stricter). Try increasing the threshold slightly in `config.py`. |
| Poor recognition accuracy | Use clearer, well-lit registration photos; add 2–3 photos per person from slightly different angles. |
| Application window is black/frozen | Another application may be using the webcam — close other apps using the camera and restart. |
| `attendance.csv` not updating | Check that the `attendance/` folder is writable and not open in another program (e.g. Excel) that has locked the file. |

## 18. Windows Compatibility

This project is designed to run locally on Windows using a standard
USB or built-in webcam, using only pip-installable Python packages
(no compiler or additional build tools required for the packages in
`requirements.txt`).

## 19. Privacy Information

- All face detection and recognition happens **locally** on your
  machine — nothing is uploaded anywhere.
- Registered face images stay inside the local `faces/` folder.
- Attendance records stay inside the local `attendance/` folder.
- No cloud face-recognition APIs, external servers, or paid services
  are used or contacted.
- Webcam video is processed frame-by-frame in memory for detection
  and recognition only; the application does not record or save
  video.
- Face images and attendance records remain entirely local to this
  project unless you manually copy or share them yourself.

## 20. Configuration / Editing Guide

All adjustable settings live in `config.py`, including:

- `CAMERA_INDEX`, `CAMERA_WIDTH`, `CAMERA_HEIGHT`, `CAMERA_FPS`
- `DETECTION_SCALE_FACTOR`, `DETECTION_MIN_NEIGHBORS`, `DETECTION_MIN_SIZE`
- `RECOGNITION_CONFIDENCE_THRESHOLD`
- `DATE_FORMAT`, `TIME_FORMAT`, `ATTENDANCE_STATUS`, `CSV_COLUMNS`
- UI colors (`COLOR_*`), `APP_TITLE`, `PANEL_HEIGHT`, `EXIT_KEY`
- `FACES_DIR`, `ATTENDANCE_FILE`, `ASSETS_DIR`
- Author information (`AUTHOR_NAME`, `AUTHOR_EMAIL`, `AUTHOR_LINKEDIN`)

Edit these values directly in `config.py` — no other files need to
be modified for basic customization.

## 21. Limitations

This project is an educational demonstration and is not claimed to
be perfectly accurate or production-ready. Recognition accuracy
depends on lighting, camera quality, image angle, and the number and
quality of registration photos. It is not intended for
security-critical or high-stakes use cases without further
development and testing.

## 22. Author Information

- **Name:** Zafir Khan
- **Email:** 2008zafirkhan@gmail.com
- **LinkedIn:** https://www.linkedin.com/in/zafir-khan-0b2098423/

## License

This project is licensed under the MIT License — see the
[LICENSE](LICENSE) file for details.
