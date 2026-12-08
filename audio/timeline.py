# Simon the Cat picture/sound timeline. DUR is the measured voice.wav
# duration; every beat is anchored to words.json / sentences.json.
import json
import os
import wave

FPS = 30
_HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(_HERE)
VOICE = os.path.join(ROOT, "voice", "voice.wav")


def _voice_dur():
    with wave.open(VOICE, "rb") as w:
        return w.getnframes() / w.getframerate()


DUR = _voice_dur()                       # 61.676 s (measured)
TOTAL = int(round(DUR * FPS))
fr = lambda f: f / FPS

WORDS = json.load(open(os.path.join(ROOT, "voice", "words.json"), encoding="utf-8"))


def word_start(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["start"])


def word_end(word, occurrence=0):
    hits = [w for w in WORDS if w["word"] == word]
    return float(hits[occurrence]["end"])


# sentence starts (exact, from sentences.json) -- the reliable anchors
SENT = {0: 0.0, 1: 3.248, 2: 8.032, 3: 11.766, 4: 15.23, 5: 19.448, 6: 23.181, 7: 26.834, 8: 28.411, 9: 31.768, 10: 35.178, 11: 38.83, 12: 42.698, 13: 46.108, 14: 49.275, 15: 52.659, 16: 56.149, 17: 58.455}

# ---- anchors from the narration (words.json / sentences.json) ----
# Legacy names kept so music.py / sfx.py / mix.py need no structural changes.
HOOK_END = SENT[1]                       # Hong Kong dock
SETTING_END = SENT[4]                    # Yangtze sail
HOOP = SENT[2]
SLIP = SENT[2]                           # hunting rats below deck
BURST = 26.834
BURST_SENT = 28.411
BLAST = SENT[5]
WALL = 43.561
GALLONS = 20.224
WAVE = SENT[12]
TEA = 13.206
WAKE = SENT[15]
SNAP = 43.561
DIED2 = SENT[17]
LUCKILY = SENT[7]
UNLUCKY = SENT[8]
VAT = SENT[10]
HOOPS = SENT[10]
STRAIN = 38.418
BALLOON = 49.75
POP = 52.264
AFTER = SENT[15]
CENTURY = SENT[17]
THEATRE = SENT[17]
STILL = SENT[17]
END = DUR

# music dropout: silent through the shell hit and wounding,
# returning warm as the medics tend Simon. Respectful.
QUAKE = 20.224
DROPOUT_START = QUAKE
RETURN = SENT[6]
CRASH = SNAP
BOWL_ANALOGY = SENT[10]
LAKE = SENT[17]

SECTIONS = [
    ("hook", 0.0, HOOK_END),
    ("setting", HOOK_END, SETTING_END),
    ("action", SETTING_END, QUAKE),
    ("dropout", QUAKE, RETURN),
    ("return", RETURN, BOWL_ANALOGY),
    ("bowl", BOWL_ANALOGY, AFTER),
    ("consequence", AFTER, LAKE),
    ("callback", LAKE, DUR),
]


def words(path):
    return json.load(open(path, encoding="utf-8"))
