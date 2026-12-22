# Generates the notification sounds bundled inside the APK (res/raw).
import math, struct, wave, sys, os
OUTDIR = sys.argv[1]
RATE = 22050

def tone(freq, dur, vol=0.6, fade=0.02, shape="sine"):
    n = int(RATE * dur)
    samples = []
    for i in range(n):
        t = i / RATE
        env = min(1.0, t / fade) * max(0.0, 1.0 - t / dur)
        if shape == "sine":
            v = math.sin(2 * math.pi * freq * t)
        else:
            v = 1.0 if math.sin(2 * math.pi * freq * t) > 0 else -1.0
        samples.append(v * env * vol)
    return samples

def silence(dur):
    return [0.0] * int(RATE * dur)

def join(*parts):
    r = []
    for p in parts:
        r.extend(p)
    return r

def write(name, samples):
    path = os.path.join(OUTDIR, "snd_" + name + ".wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1.0, min(1.0, s)) * 32767)) for s in samples))
    print("wrote", path)

write("chime", join(tone(880, 0.25), tone(1175, 0.35)))
write("bell", join(tone(660, 0.6, 0.5, 0.005), tone(990, 0.5, 0.3, 0.005)))
write("pulse", join(tone(440, 0.12, 0.6, 0.005, "square"), silence(0.08),
                    tone(440, 0.12, 0.6, 0.005, "square"), silence(0.08),
                    tone(660, 0.2, 0.6, 0.005, "square")))
write("soft", join(tone(523, 0.4, 0.35, 0.1), tone(659, 0.5, 0.3, 0.12)))
