#author: mukti
import sys
from rich import print
from time import sleep

def printLyrics():
    lines = [
        ("khat (unsend)", 0.09),     
        ("............", 0.09),
        ("Tu pareshannn", 0.09999999),
        ("kar rahi hai", 0.09999999),
        ("phir bhi masoommm", 0.09999999),
        ("lag rahi hai", 0.09999999),
        ("Tere liye mandir jaaun", 0.15),
        ("Tere naam ka dia jalaaun", 0.15),
        ("Hasta rahe tu chaahe jo ho", 0.15),
        ("Teri hasi ko nazar na lage", 0.15),
        ("............", 0.09),
    ]

    delays = [1, 1, 1.8, 1.0, 1.0, 1.2, 2, 2, 1.5, 1]


    for i, (line, char_delay) in enumerate(lines):
        for char in line:
            if line == "khat (unsend)":
                print(f"[bold italic #000000]{char}[/bold italic #000000]", end="")
            else:
                print(f"[bold italic #1e90ff]{char}[/bold italic #1e90ff]", end="")
            sys.stdout.flush()
            sleep(char_delay)

        print()

        if i == len(lines) - 1:
            print("[blink][bold italic #1e90ff]🎵🎶🎵[/bold italic #1e90ff][/blink]")

        sleep(delays[i])

if __name__ == "__main__":
    printLyrics()