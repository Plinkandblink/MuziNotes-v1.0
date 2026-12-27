import time
import pygame
import sys
import os
pygame.mixer.init()
settings = {
    "time_between_notes" : 1,
    "notes_volume" : 1
}
notes = {
    1 : "A",
    2 : "A#",
    3 : "B",
    4 : "C",
    5 : "C#",
    6 : "D",
    7 : "D#",
    8 : "E",
    9 : "F",
    10 : "F#",
    11 : "G",
    12: "G#",
    "A" : 1,
    "A#" : 2,
    "B" : 3,
    "C" : 4,
    "C#" : 5,
    "D" : 6,
    "D#" : 7,
    "E" : 8,
    "F" : 9,
    "F#" : 10,
    "G" : 11,
    "G#": 12
}
major_interval = [2, 2, 1, 2, 2, 2]
minor_interval = [2, 1, 2, 2, 1, 2]
majorchordrule = ["Major", "Minor", "Minor", "Major", "Major", "Minor", "Diminished"]
minorchordrule = ["Minor", "Diminished", "Major", "Minor", "Minor", "Major", "Major"]

def notelimit(x):
    if x > 12:
        x -= 12
    return x

def scalemagic(scale_type, note_root, scale):
    noteorder = notes[note_root]
    scaleinuse = []

    if scale_type == "M":
        scaleinuse = major_interval
    elif scale_type == "m":
        scaleinuse = minor_interval

    for i in scaleinuse:
        noteorder += i
        noteorder = notelimit(noteorder)
        scale.append(notes[noteorder])
    return scale

def settings_change():
    settingtochange = int(input("Type: 1 - change timer between notes (sec) 2 - notes volume "))
    if settingtochange == 1:
        settings["time_between_notes"] = float(input("New cooldown = "))
    if settingtochange == 2:
        settings["notes_volume"] = float(input("New volume (0.0 - 1.0) = "))

def makepath(originalpath):
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    return os.path.join(base_path, originalpath)


def play_note(note):
    sound = pygame.mixer.Sound(makepath(f"Notes/piano-mp3_{note}6.mp3"))
    sound.set_volume(settings["notes_volume"])
    sound.play()

def chord_maker_for_scale(scale):
    chords = []
    for i in range(len(scale)):
        firstnote = scale[i]
        secondnote = scale[(i + 2) % 7]
        thirdnote = scale[(i + 4) % 7]

        chords.append([firstnote, secondnote, thirdnote])
    return chords



def main():
    print("Hello!")
    while True:
        scale = []
        note_root = []
        settings_answer = input("Enter settings? (y/n) ")
        if settings_answer == "y":
            settings_change()
        else:
            print("Type what scale you need (ex: A# or G)" , end = " ")

            note_root = input()
            scale.append(note_root)

            print("What kind of Scale? (M-major, m-minor)", end = " ")

            scaletype = input()
            scale = scalemagic(scaletype, note_root, scale)

            print("Your scale is:")
            print(scale)
            for i in scale:
                play_note(i)
                time.sleep(settings["time_between_notes"])
            chords = chord_maker_for_scale(scale)
            for i in range(len(chords)):
                if scaletype == "M":
                    print(f"{chords[i]} {majorchordrule[i]}")
                elif scaletype == "m":
                    print(f"{chords[i]} {minorchordrule[i]}")
            while True:
                answer = input("Play chord (n to leave, 1-7 for chord): ")
                if answer == "n":
                    break
                else:
                    answer = int(answer)
                    answer -= 1
                    current_chord = chords[answer]
                    for i in current_chord:
                        play_note(i)
                        time.sleep(settings["time_between_notes"])

if __name__ == "__main__":
    main()

        