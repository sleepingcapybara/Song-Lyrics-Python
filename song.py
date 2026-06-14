import time
import os

def clear():
    os.system("cls" if os.name == "nt" else "clear")

lyrics = [
    ("It's crazy, but it's true", 0.15),
    ("There's nothing I won't do", 0.15),
    ("I'd risk it all for you", 0.15),
]

for line, speed in lyrics:
    for char in line:
        print(char, end="", flush=True)
        time.sleep(speed)
    print()
    time.sleep(1)