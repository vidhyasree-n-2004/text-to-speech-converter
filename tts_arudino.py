import pyttsx3
import serial
import time

# Connect to Arduino (change COM3 to your correct port)
arduino = serial.Serial('COM3', 9600)
time.sleep(2)  # wait for the connection to establish

# Initialize Text-to-Speech engine
engine = pyttsx3.init()
engine.setProperty('rate', 170)
engine.setProperty('volume', 1.0)

while True:
    text = input("Enter your command (on/off/exit): ").lower()

    if text == "exit":
        print("Exiting program...")
        engine.say("Goodbye")
        engine.runAndWait()
        break

    engine.say(f"You said {text}")
    engine.runAndWait()

    if text == "on":
        arduino.write(b'1')
    elif text == "off":
        arduino.write(b'0')
    else:
        print("Invalid command! Type 'on', 'off', or 'exit'.")

print("Program ended.")