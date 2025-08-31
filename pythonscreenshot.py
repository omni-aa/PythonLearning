import time

import pyautogui

for i in range(5):
    screenshot = pyautogui.screenshot()
    screenshot.save(f"{i}screenshot.png")
    print("screenshotsavesd")
    time.sleep(1)