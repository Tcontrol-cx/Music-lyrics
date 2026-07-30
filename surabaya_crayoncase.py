import time 
import sys 

lyrics = [
    ("\nBasa basi lawas itu terus melekat", 0.09),
    ("Di dalam benak", 0.07),
    ("lalu lintas...", 0.1),
    ("Bergerak...", 0.10),
    ("Aku terus bertanya", 0.10),
    ("Kapankah jawaban darimu datang?", 0.08),
    ("Ku rasa arahku telah menghilang", 0.08),
    ("Terkecundang...", 0.1)
]

delays = [3.9, 2.8, 2.8, 3.1, 3.7, 5.25, 5.0]

def animate_text (text, char_delay=0.1):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(char_delay)
    sys.stdout.write("\n")
    sys.stdout.flush()

def main():
    for i, (text, char_delay) in enumerate(lyrics):
        animate_text(text, char_delay)
        if i < len(lyrics) - 1:
            # Calculate the time until the next line should start
            next_line_delay = max(0, delays[i] - len(text) * char_delay)
            time.sleep(next_line_delay)

if __name__ == "__main__":
    main()