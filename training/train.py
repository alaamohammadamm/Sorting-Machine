import time
import threading
from picamera2 import Picamera2

# Initialize the camera
picam2 = Picamera2()
config = picam2.create_preview_configuration()
picam2.configure(config)
picam2.start()

print("--- Raspberry Pi Camera Controller ---")
print("1. Press ENTER to start capturing images.")
print("2. Press ENTER again to stop.")
print("3. Type 'exit' and press ENTER to quit the program.")

capturing = False
keep_running = True


def capture_loop():
    """Function to handle the image saving in a background thread."""
    global capturing
    count = 0
    while keep_running:
        if capturing:
            timestamp = time.strftime("%Y%m%d-%H%M%S")
            filename = f"image_{timestamp}_{count}.jpg"
            picam2.capture_file(filename)
            print(f" Saved: {filename}")
            count += 1
            # Adjust sleep time to change the frequency of shots while 'active'
            time.sleep(1)
        else:
            time.sleep(0.1)


# Start the capture thread
thread = threading.Thread(target=capture_loop, daemon=True)
thread.start()

try:
    while True:
        user_input = input().lower()

        if user_input == 'exit':
            keep_running = False
            break

        # Toggle capturing state
        capturing = not capturing

        if capturing:
            print(">> STARTED CAPTURING (Press Enter to Stop)")
        else:
            print(">> STOPPED (Press Enter to Start again)")

except KeyboardInterrupt:
    pass

finally:
    print("Closing camera...")
    picam2.stop()
