"""
attendance_manager.py

Handles attendance date/time generation, duplicate-attendance
prevention, and reading/writing the local attendance CSV file.
No attendance data is ever transmitted anywhere — it is stored
only in attendance/attendance.csv on this machine.
"""

import os
from datetime import datetime

import pandas as pd

import config


class AttendanceManager:
    """Manages creation and updates of the local attendance CSV file."""

    def __init__(self, csv_path: str = config.ATTENDANCE_FILE):
        self.csv_path = csv_path
        self._ensure_csv_exists()
        # Track (name, date) pairs already marked present today, kept in
        # memory to avoid re-reading the CSV on every single frame.
        self._marked_today = self._load_marked_pairs()

    def _ensure_csv_exists(self):
        """Creates the attendance directory and CSV file if missing."""
        directory = os.path.dirname(self.csv_path)
        if directory and not os.path.isdir(directory):
            os.makedirs(directory, exist_ok=True)

        if not os.path.exists(self.csv_path):
            df = pd.DataFrame(columns=config.CSV_COLUMNS)
            df.to_csv(self.csv_path, index=False)

    def _load_marked_pairs(self):
        """Loads existing (Name, Date) pairs from the CSV into a set."""
        try:
            df = pd.read_csv(self.csv_path)
        except (pd.errors.EmptyDataError, FileNotFoundError):
            return set()

        if "Name" not in df.columns or "Date" not in df.columns:
            return set()

        return set(zip(df["Name"], df["Date"]))

    @staticmethod
    def get_current_date() -> str:
        """Returns the current system date formatted per config.DATE_FORMAT."""
        return datetime.now().strftime(config.DATE_FORMAT)

    @staticmethod
    def get_current_time() -> str:
        """Returns the current system time formatted per config.TIME_FORMAT."""
        return datetime.now().strftime(config.TIME_FORMAT)

    def is_already_marked(self, name: str) -> bool:
        """Checks whether `name` has already been marked present today."""
        today = self.get_current_date()
        return (name, today) in self._marked_today

    def mark_attendance(self, name: str) -> bool:
        """
        Marks a person present for today, unless already marked.

        Returns:
            bool: True if a new attendance record was created,
                  False if the person was already marked today.
        """
        today = self.get_current_date()

        if (name, today) in self._marked_today:
            return False

        now_time = self.get_current_time()
        new_record = pd.DataFrame(
            [[name, today, now_time, config.ATTENDANCE_STATUS]],
            columns=config.CSV_COLUMNS,
        )

        new_record.to_csv(
            self.csv_path, mode="a", header=False, index=False
        )

        self._marked_today.add((name, today))
        return True

    def get_today_present_count(self) -> int:
        """Returns how many unique people have been marked present today."""
        today = self.get_current_date()
        return sum(1 for (_, date) in self._marked_today if date == today)
