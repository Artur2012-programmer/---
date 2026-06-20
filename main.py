from pygame import *
from pygame import mixer
import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import threading
import sys

init()
mixer.init()

WIDTH, HEIGHT = 900, 600
win = display.set_mode((WIDTH, HEIGHT))
display.set_caption("Karaoke Recorder")

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (220, 50, 50)
GREEN = (0, 200, 0)
my_font = font.Font(None, 40)
clock = time.Clock()

record_btn = Rect(350, 250, 200, 80)

DURATION = 20
SAMPLE_RATE = 44100

recording = False

def draw_text(text, x, y, color=WHITE):
    img = my_font.render(text, True, color)
    win.blit(img, (x, y))


def record_voice():
    global recording

    recording = True

    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype='int16'
    )

    sd.wait()

    wav.write("voice_record.wav", SAMPLE_RATE, audio)

    recording = False


def play_minus():
    mixer.music.load("minus_music.mp3")
    mixer.music.play()


def start_recording():
    threading.Thread(target=play_minus).start()
    threading.Thread(target=record_voice).start()

while True:
    clock.tick(60)
    mouse_pos = mouse.get_pos()

    for e in event.get():

        if e.type == QUIT:
            quit()
            sys.exit()

        if e.type == MOUSEBUTTONDOWN:
            if record_btn.collidepoint(e.pos):
                start_recording()

    win.fill(BLACK)

    color = RED if record_btn.collidepoint(mouse_pos) else GREEN
    draw.rect(win, color, record_btn)

    draw_text("ЗАПИС", 400, 270)

    if recording:
        draw_text("Йде запис...", 350, 100)
    else:
        draw_text("Готово", 380, 100)

    display.flip()