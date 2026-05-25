import sounddevice as sd
import numpy as np
import os

def run_clap_open():
    threshold = 5.8
    opened = False

    print("👏 Clap to Open Started...")
    print("Clap to open Google")

    def callback(indata, frames, time, status):
        nonlocal opened

        volume = np.linalg.norm(indata)

        if volume > threshold and not opened:
            print("👏 Clap detected!")

            with open("google.url", "w") as file:
                file.write("[InternetShortcut]\n")
                file.write("URL=https://google.com\n")

            os.startfile("google.url")
            opened = True

    with sd.InputStream(callback=callback):
        while not opened:
            pass