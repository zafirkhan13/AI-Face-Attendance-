"""
main.py

Face Attendance System — application entry point.

Runs the real-time webcam loop: captures frames, detects faces,
recognizes registered people, marks attendance automatically,
and renders a clean, professional dark-themed status overlay.

Run with:
    python main.py

Press 'Q' to quit.

Author: Zafir Khan
Email:  2008zafirkhan@gmail.com
LinkedIn: https://www.linkedin.com/in/zafir-khan-0b2098423/
"""

import sys
import cv2

import config
from face_detector import FaceDetector
from face_recognizer import FaceRecognizer
from attendance_manager import AttendanceManager


def open_camera():
    """
    Attempts to open the configured webcam.

    Returns:
        cv2.VideoCapture: an opened capture object.

    Raises:
        RuntimeError: if the camera cannot be opened.
    """
    capture = cv2.VideoCapture(config.CAMERA_INDEX)

    if not capture.isOpened():
        raise RuntimeError(
            f"Could not open webcam at index {config.CAMERA_INDEX}. "
            "Check that a webcam is connected, not in use by another "
            "application, and that CAMERA_INDEX in config.py is correct."
        )

    capture.set(cv2.CAP_PROP_FRAME_WIDTH, config.CAMERA_WIDTH)
    capture.set(cv2.CAP_PROP_FRAME_HEIGHT, config.CAMERA_HEIGHT)
    capture.set(cv2.CAP_PROP_FPS, config.CAMERA_FPS)

    return capture


def draw_face_box(frame, box, name, is_known):
    """Draws a bounding box and name label around a detected face."""
    x, y, w, h = box
    color = config.COLOR_KNOWN_BOX if is_known else config.COLOR_UNKNOWN_BOX

    cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)

    label = name if is_known else "Unknown Person"
    label_y = y - 12 if y - 12 > 12 else y + h + 22

    cv2.putText(
        frame, label, (x, label_y),
        cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2, cv2.LINE_AA,
    )


def draw_info_panel(frame, recognized_name, status_text, camera_online,
                     registered_count, present_count):
    """
    Draws a clean, professional dark status panel at the bottom of the
    frame containing recognition status, date/time, and system status.
    """
    height, width = frame.shape[:2]
    panel_top = height - config.PANEL_HEIGHT

    overlay = frame.copy()
    cv2.rectangle(
        overlay, (0, panel_top), (width, height),
        config.COLOR_BACKGROUND_PANEL, thickness=-1,
    )
    # Slight transparency for a subtle, non-cluttered look
    cv2.addWeighted(overlay, 0.85, frame, 0.15, 0, frame)

    cv2.line(
        frame, (0, panel_top), (width, panel_top),
        config.COLOR_ACCENT, 1,
    )

    date_str = AttendanceManager.get_current_date()
    time_str = AttendanceManager.get_current_time()

    font = cv2.FONT_HERSHEY_SIMPLEX
    left_x = 20
    line1_y = panel_top + 30
    line2_y = panel_top + 58
    line3_y = panel_top + 86
    line4_y = panel_top + 114

    # Left column — recognition result
    cv2.putText(frame, "Recognized:", (left_x, line1_y), font, 0.55,
                config.COLOR_TEXT_SECONDARY, 1, cv2.LINE_AA)
    cv2.putText(frame, recognized_name, (left_x + 130, line1_y), font, 0.6,
                config.COLOR_TEXT_PRIMARY, 2, cv2.LINE_AA)

    cv2.putText(frame, "Status:", (left_x, line2_y), font, 0.55,
                config.COLOR_TEXT_SECONDARY, 1, cv2.LINE_AA)
    cv2.putText(frame, status_text, (left_x + 130, line2_y), font, 0.6,
                config.COLOR_TEXT_PRIMARY, 2, cv2.LINE_AA)

    cv2.putText(frame, f"Date: {date_str}   Time: {time_str}",
                (left_x, line3_y), font, 0.55,
                config.COLOR_TEXT_SECONDARY, 1, cv2.LINE_AA)

    cv2.putText(frame, "Press Q to quit", (left_x, line4_y), font, 0.5,
                config.COLOR_TEXT_SECONDARY, 1, cv2.LINE_AA)

    # Right column — system status
    right_x = width - 300
    cam_color = config.COLOR_STATUS_ONLINE if camera_online else config.COLOR_STATUS_OFFLINE
    cam_text = "ONLINE" if camera_online else "OFFLINE"

    cv2.putText(frame, "Camera:", (right_x, line1_y), font, 0.55,
                config.COLOR_TEXT_SECONDARY, 1, cv2.LINE_AA)
    cv2.putText(frame, cam_text, (right_x + 110, line1_y), font, 0.6,
                cam_color, 2, cv2.LINE_AA)

    cv2.putText(frame, "Registered:", (right_x, line2_y), font, 0.55,
                config.COLOR_TEXT_SECONDARY, 1, cv2.LINE_AA)
    cv2.putText(frame, str(registered_count), (right_x + 110, line2_y), font, 0.6,
                config.COLOR_TEXT_PRIMARY, 2, cv2.LINE_AA)

    cv2.putText(frame, "Present today:", (right_x, line3_y), font, 0.55,
                config.COLOR_TEXT_SECONDARY, 1, cv2.LINE_AA)
    cv2.putText(frame, str(present_count), (right_x + 150, line3_y), font, 0.6,
                config.COLOR_TEXT_PRIMARY, 2, cv2.LINE_AA)

    cv2.putText(frame, "Attendance: auto-recorded locally", (right_x, line4_y),
                font, 0.45, config.COLOR_TEXT_SECONDARY, 1, cv2.LINE_AA)

    # Title bar
    cv2.rectangle(frame, (0, 0), (width, 40), config.COLOR_BACKGROUND_PANEL, -1)
    cv2.putText(frame, config.APP_TITLE, (20, 27), font, 0.75,
                config.COLOR_TEXT_PRIMARY, 2, cv2.LINE_AA)


def run():
    print(f"{config.APP_TITLE}")
    print(f"Author: {config.AUTHOR_NAME} ({config.AUTHOR_EMAIL})")
    print("Loading registered faces...")

    recognizer = FaceRecognizer()
    try:
        registered_count = recognizer.load_and_train()
    except RuntimeError as error:
        print(f"[ERROR] {error}")
        sys.exit(1)

    if registered_count == 0:
        print(
            "[WARNING] No registered faces were found or trained. "
            "Add images to the 'faces/<PersonName>/' folders and restart. "
            "The application will still run and detect faces, but every "
            "face will be shown as 'Unknown Person' until people are "
            "registered."
        )
    else:
        print(f"Loaded {registered_count} registered person(s).")

    detector = FaceDetector()
    attendance = AttendanceManager()

    try:
        capture = open_camera()
    except RuntimeError as error:
        print(f"[ERROR] {error}")
        sys.exit(1)

    camera_online = True
    print("Camera started. Press Q in the window to quit.")

    try:
        while True:
            success, frame = capture.read()

            if not success or frame is None:
                camera_online = False
                print("[ERROR] Failed to read frame from webcam. Retrying...")
                continue

            camera_online = True
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.equalizeHist(gray)

            faces = detector.detect_faces(frame)

            recognized_name = "No face detected"
            status_text = "Waiting"

            if len(faces) == 0:
                recognized_name = "No face detected"
                status_text = "Waiting"
            else:
                for box in faces:
                    name, confidence, is_known = recognizer.recognize(gray, box)
                    draw_face_box(frame, box, name, is_known)

                    if is_known:
                        newly_marked = attendance.mark_attendance(name)
                        recognized_name = name
                        status_text = "PRESENT" if newly_marked else "ALREADY MARKED"
                    else:
                        recognized_name = "Unknown Person"
                        status_text = "NOT RECOGNIZED"

            present_count = attendance.get_today_present_count()

            draw_info_panel(
                frame,
                recognized_name=recognized_name,
                status_text=status_text,
                camera_online=camera_online,
                registered_count=registered_count,
                present_count=present_count,
            )

            cv2.imshow(config.APP_TITLE, frame)

            key = cv2.waitKey(1) & 0xFF
            if key == ord(config.EXIT_KEY):
                print("Exit key pressed. Shutting down...")
                break

    except KeyboardInterrupt:
        print("Interrupted by user. Shutting down...")

    finally:
        capture.release()
        cv2.destroyAllWindows()
        print("Camera released. Attendance saved at:", config.ATTENDANCE_FILE)


if __name__ == "__main__":
    run()
