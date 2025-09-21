import serial
import time
ser = serial.Serial('COM4', 9600, timeout=1)
time.sleep(2)  

def play_note(note, duration):
    command = f"{note}:{duration}\n"
    ser.write(command.encode())
    print(f"Sent: {command.strip()}")
    time.sleep(duration / 1000 + 0.1)

song = [
    ("C4", 500), ("C4", 250), ("D4", 500), ("C4", 500), ("F4", 500), ("E4", 1000),
    ("C4", 500), ("C4", 250), ("D4", 500), ("C4", 500), ("G4", 500), ("F4", 1000),

]

print("Playing song...")
for note, duration in song:
    play_note(note, duration)
while True:
    user_input = input("Enter note and duration (e.g., 'C4:500') or 'quit' to stop: ")
    if user_input.lower() == "quit":
        break
    try:
        note, duration = user_input.split(":")
        play_note(note, int(duration))
    except ValueError:
        print("Invalid format! Use 'NOTE:duration' (e.g., 'C4:500')")

ser.close()