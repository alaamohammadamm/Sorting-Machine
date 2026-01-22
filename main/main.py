import cv2
import time
import numpy as np
from model import Model
from picamera2 import Picamera2
import servo
import RPi.GPIO as GPIO

# Camera Settings (DEFAULT VALUES: exposure: 1000000, gain: 2.0)

exposure = 1000000
gain = 2.0

LED_PIN = 23
GPIO.setmode(GPIO.BCM)
GPIO.setup(LED_PIN, GPIO.OUT)
GPIO.output(LED_PIN, GPIO.HIGH)

cv2.waitKey(500)

# Initialize Model
model = Model()

# Initialize Servos
sortingServo = servo.SortServo()
trapdoorServo = servo.TrapdoorServo()

# Set servos to starting position.
sortingServo.move_middle()
trapdoorServo.close()


def main():
    try:

        # Set up camera settings, class counts, and sort variable.
        cam = Picamera2()
        cam.framerate = 100
        cam.configure(cam.create_preview_configuration(main={"format": "BGR888"}))
        cam.start()
        cam.set_controls({"ExposureTime": exposure, "AnalogueGain": gain})
        time.sleep(2)
        class0_count = 0
        class1_count = 0

        sort = False

        while True:
            # Capture frame.
            frame = cam.capture_array()
            frame = cv2.flip(frame, 1)

            # Display preview.
            cv2.imshow("Camera Feed", cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
            cv2.waitKey(50)

            # Model prediction.
            result = model.assess(frame)

            # Sorting Logic

            label1 = "red"
            label2 = "yellow"
            label3 = "none"

            if (result == label1) and sort:
                sortingServo.move_right()
                trapdoorServo.open()
                print("sorting red (right)")
                sort = False
                class1_count += 1

            if (result == label2) and sort:
                sortingServo.move_left()
                trapdoorServo.open()
                print("sorting yellow (left)")
                sort = False
                class0_count += 1
            if (result == label3) and not sort:
                trapdoorServo.close()
                sort = True

    except KeyboardInterrupt:
        print("\n\nSorting terminated")
        print("Yellow:", class0_count)
        print("Red:", class1_count)


main()

# Turn off LED and cleanup pins.
GPIO.output(LED_PIN, GPIO.LOW)
GPIO.cleanup()
