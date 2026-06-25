"""
ss.py — Screenshot Module for ANNA
=====================================
Captures a screenshot using PyAutoGUI and saves it to disk.

Usage:
    from ss import screenshot
    sc = screenshot()
    sc.capture(0, "my_screenshot", "output.jpg")
"""

import pyautogui
import time
from datetime import datetime


class screenshot:
    """Handles screenshot capture for the ANNA voice assistant."""

    def capture(self, delay: int = 0, label: str = "screenshot", filename: str = "screenshot.png") -> str:
        """Capture a screenshot and save it to a file.

        Args:
            delay:    Seconds to wait before taking the screenshot (default 0).
            label:   A label printed to the console (e.g. 'robo camera').
            filename: Output file path/name (default 'screenshot.png').

        Returns:
            The path to the saved screenshot file.
        """
        if delay > 0:
            time.sleep(delay)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        save_path = f"{timestamp}_{filename}" if not filename.startswith("/") else filename

        img = pyautogui.screenshot()
        img.save(save_path)
        print(f"[{label}] Screenshot saved to: {save_path}")
        return save_path


if __name__ == "__main__":
    sc = screenshot()
    path = sc.capture(0, "test", "test_screenshot.png")
    print(f"Saved: {path}")
