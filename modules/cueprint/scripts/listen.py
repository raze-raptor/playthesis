"""Generate a shuffled listening test using Python 3 and no external packages."""
import math
import random
import sys
import wave
from pathlib import Path
from struct import pack

RATE = 44100
# Frequency sequence, seconds per note, gain
PALETTE = {
    "hover": ([880], .055, .10),
    "press": ([440], .09, .25),
    "open": ([440, 660], .12, .22),
    "close": ([660, 440], .12, .22),
    "success": ([660, 880, 1320], .145, .28),
    "failure": ([330, 311, 220], .105, .24),
}


def tone(hz, duration, gain):
    frames = round(RATE * duration)
    data = bytearray()
    for i in range(frames):
        t = i / RATE
        phase = math.tau * hz * t
        envelope = min(1, t / .004, (frames - i - 1) / (.012 * RATE))
        signal = math.sin(phase) + .2 * math.sin(phase * 2)
        data.extend(pack("<h", round(32767 * gain * envelope * math.exp(-3*t/duration) * signal)))
    return bytes(data)


def main(folder):
    folder.mkdir(parents=True, exist_ok=False)
    names = list(PALETTE)
    random.SystemRandom().shuffle(names)
    key = []
    for index, name in enumerate(names, 1):
        notes, duration, gain = PALETTE[name]
        with wave.open(str(folder / ("%02d.wav" % index)), "wb") as clip:
            clip.setparams((1, 2, RATE, 0, "NONE", "NONE"))
            for hz in notes:
                clip.writeframes(tone(hz, duration, gain))
        key.append("%02d  %s" % (index, name))
    (folder / "answers.txt").write_text("\n".join(key)+"\n", encoding="utf-8")
    print("Play 01.wav through 06.wav before opening answers.txt in", folder)


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "listening-test"))
