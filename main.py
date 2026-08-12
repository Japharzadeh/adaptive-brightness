import cv2
import time
import subprocess
import threading

MIN_BRIGHTNESS = 10
MAX_BRIGHTNESS = 100

CHECK_INTERVAL = 5.0

FRAME_WIDTH = 96
FRAME_HEIGHT = 72

SMOOTHING_STEPS = 12
SMOOTHING_DELAY = 0.025

BRIGHTNESS_THRESHOLD = 2

current_brightness = None
target_brightness = None

brightness_lock = threading.Lock()
camera_lock = threading.Lock()

def set_screen_brightness(percent):
    percent = max(
        MIN_BRIGHTNESS,
        min(MAX_BRIGHTNESS, int(round(percent)))
    )

    subprocess.run(
        [
            "brightnessctl",
            "set",
            f"{percent}%"
        ],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

def get_current_brightness():
    try:
        result = subprocess.run(
            ["brightnessctl", "get"],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True
        )

        current = int(result.stdout.strip())

        result = subprocess.run(
            ["brightnessctl", "max"],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True
        )

        maximum = int(result.stdout.strip())

        if maximum <= 0:
            return 50.0

        return (current / maximum) * 100.0

    except Exception:
        return 50.0

def calculate_screen_brightness(light_percent):

    if light_percent < 15:
        brightness = 25

    elif light_percent < 30:
        brightness = 40

    elif light_percent < 50:
        brightness = 60

    elif light_percent < 70:
        brightness = 75

    else:
        brightness = 90

    brightness += 10

    brightness *= 1.20

    return min(100, brightness)

def change_brightness_smoothly(target):

    global current_brightness

    with brightness_lock:
        current = current_brightness

    if current is None:
        current = get_current_brightness()

        with brightness_lock:
            current_brightness = current

    difference = target - current

    if abs(difference) < BRIGHTNESS_THRESHOLD:
        return

    step = difference / SMOOTHING_STEPS

    for _ in range(SMOOTHING_STEPS):

        current += step

        current = max(
            MIN_BRIGHTNESS,
            min(MAX_BRIGHTNESS, current)
        )

        brightness_value = int(round(current))

        with brightness_lock:
            previous = current_brightness

        if previous is None or abs(brightness_value - int(round(previous))) >= 1:

            set_screen_brightness(brightness_value)

            with brightness_lock:
                current_brightness = brightness_value

        time.sleep(SMOOTHING_DELAY)

    with brightness_lock:
        current_brightness = float(target)


def detect_environment_light():

    global target_brightness

    with camera_lock:

        cap = cv2.VideoCapture(0)

        if not cap.isOpened():
            return

        cap.set(
            cv2.CAP_PROP_FRAME_WIDTH,
            FRAME_WIDTH
        )

        cap.set(
            cv2.CAP_PROP_FRAME_HEIGHT,
            FRAME_HEIGHT
        )

        time.sleep(0.1)

        ret, frame = cap.read()

        cap.release()

    if not ret:
        return

    small = cv2.resize(
        frame,
        (FRAME_WIDTH, FRAME_HEIGHT),
        interpolation=cv2.INTER_AREA
    )

    gray = cv2.cvtColor(
        small,
        cv2.COLOR_BGR2GRAY
    )

    average_brightness = float(gray.mean())

    light_percent = (
        average_brightness / 255.0
    ) * 100.0

    new_target = calculate_screen_brightness(
        light_percent
    )

    with brightness_lock:
        old_target = target_brightness
        target_brightness = new_target

    if old_target != new_target:

        change_brightness_smoothly(
            new_target
        )

def camera_worker():

    while True:

        start = time.monotonic()

        detect_environment_light()

        elapsed = (
            time.monotonic() - start
        )

        remaining = (
            CHECK_INTERVAL - elapsed
        )

        if remaining > 0:
            time.sleep(remaining)

def main():

    global current_brightness
    global target_brightness

    current_brightness = (
        get_current_brightness()
    )

    target_brightness = (
        current_brightness
    )

    camera_thread = threading.Thread(
        target=camera_worker,
        daemon=True
    )

    camera_thread.start()

    try:

        while True:
            time.sleep(60)

    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()