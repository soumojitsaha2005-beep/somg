import time
import sys
def print_lyrics():
    lyrics= [
        "Tohre Aage Main Sabko Jhuka Doon....",
"Tohre Sapne Falak Pe Bitha Doon....",
"Kala Tika Main Tohe Laga Doon....",
"Rakhiyo Mujhpe Bharosa Zara....",
    ]

    delay=[1.0,0.8,1.9,0.2]

    print("Chupke chupke se mehka kiya.........\n")
    time.sleep(1.4)

    for i, line in enumerate(lyrics):
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(0.1)
        print()
        time.sleep(delay[i])
print_lyrics()