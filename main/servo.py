import RPi.GPIO as GPIO
import time


class TrapdoorServo:
    """
    This class controls the movements of the trapdoor servo motor that's located above the sorting servo.
    To calibrate this motor, adjust ONLY the center variable to adjust the middle position of the servo.
    This value can be between 2-12, but somewhere in the 7-9 range is recommended. To adjust how much the servo
    moves, you can adjust the change of value that happens when calling ChangeDutyCycle.
    """

    servoPIN = 17
    center = 8

    def __init__(self):
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.servoPIN, GPIO.OUT)
        self.p = GPIO.PWM(self.servoPIN, 50)  # GPIO 17 for PWM with 50Hz
        self.p.start(0)  # Initialization

    def open(self):
        self.p.ChangeDutyCycle(self.center - 4)
        time.sleep(0.2)
        self.end()

    def close(self):
        self.p.ChangeDutyCycle(self.center)
        time.sleep(0.2)
        self.end()

    def end(self):
        self.p.ChangeDutyCycle(0)
        time.sleep(0.2)


class SortServo:
    """
    This class controls the movements of the sorting servo motor that's located below the trapdoor servo.
    To calibrate this motor, adjust ONLY the center variable to adjust the middle position of the servo.
    This value can be between 2-12, but somewhere in the 5-7 range is recommended. To adjust how much the servo
    moves, you can adjust the change of value that happens when calling ChangeDutyCycle.
    """

    servoPIN = 4
    center = 6.75

    def __init__(self):
        GPIO.setmode(GPIO.BCM)
        GPIO.setup(self.servoPIN, GPIO.OUT)
        self.p = GPIO.PWM(self.servoPIN, 50)  # GPIO 17 for PWM with 50Hz
        self.p.start(0)  # Initialization

    def move_right(self):
        self.p.ChangeDutyCycle(self.center + 1.5)
        time.sleep(0.3)
        self.end()

    def move_left(self):
        self.p.ChangeDutyCycle(self.center - 1.5)
        time.sleep(0.3)
        self.end()

    def move_middle(self):
        self.p.ChangeDutyCycle(self.center)
        time.sleep(0.3)
        self.end()

    def end(self):
        self.p.ChangeDutyCycle(0)
        time.sleep(0.2)
