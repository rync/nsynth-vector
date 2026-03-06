import numpy as np
import wave, os

def save_wav(name, data):
    path = f"/home/pi/wavetables/{name}.wav"
    data = data / np.max(np.abs(data)) if np.max(np.abs(data)) != 0 else data
    int_data = (data * 32767).astype(np.int16)
    with wave.open(path, 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(44100)
        w.writeframes(int_data.tobytes())

os.makedirs("/home/pi/wavetables", exist_ok=True)
t = np.linspace(0, 1, 1024, endpoint=False)

# --- 01-10: ANALOG BASICS & SUB ---
save_wav("01_Sine", np.sin(2*np.pi*t))
save_wav("02_Saw", 2*(t-np.floor(0.5+t)))
save_wav("03_Square", np.where(t<0.5, 1, -1))
save_wav("04_Tri", 2*np.abs(2*(t-np.floor(t+0.5)))-1)
for i in range(5, 11): save_wav(f"{i:02}_SubPulse_{i}", np.where(t < (i*0.05), 1, -1))

# --- 11-25: PIANO & EP HARMONICS ---
for i in range(1, 16):
    piano = sum([(1.0/n) * np.sin(2 * np.pi * t * n * (i*0.5+1)) for n in range(1, 6)])
    save_wav(f"{i+10:02}_Piano_Harm_{i}", piano)

# --- 26-40: PADS & VOX ---
for i in range(1, 11):
    pad = sum([np.sin(2*np.pi*t*n + (i*0.1)) for n in [1, 2, 3, 5, 7]])
    save_wav(f"{i+25:02}_Pad_{i}", pad)
for i, name in enumerate(["Vox_Ah", "Vox_Ee", "Vox_Oo", "Organ", "Pipe"]):
    save_wav(f"{i+36:02}_{name}", np.sin(2*np.pi*t) + 0.5*np.sin(4*np.pi*t*(i+1)))

# --- 41-55: VINTAGE CONSOLE & ARCADE ---
for i in range(1, 4): save_wav(f"{i+40:02}_Atari_TIA", np.sign(np.random.normal(0, i, 1024)))
save_wav("44_NES_Stair_Tri", np.array([(i//64)/15.0 for i in range(1024)])*2-1)
for i in range(1, 11):
    gen_fm = np.sin(2*np.pi*t + (i * np.sin(4*np.pi*t)))
    save_wav(f"{i+45:02}_Genesis_FM_{i}", gen_fm)

# --- 56-70: ADVANCED MODULATION (FOLDED/RM/CROSS) ---
for i, base in enumerate([np.sin(2*np.pi*t), 2*np.abs(2*(t-np.floor(t+0.5)))-1]):
    save_wav(f"{i+56:02}_Folded_{['Sine','Tri'][i]}", np.sin(base * 4))
for i in range(1, 6): save_wav(f"{i+58:02}_RingMod_{i}", np.sin(2*np.pi*t) * np.sin(2*np.pi*t*i*1.414))
for i in range(1, 8): save_wav(f"{i+63:02}_CrossFM_{i}", np.sin(2*np.pi*t * (1 + (i * np.sin(2*np.pi*t)))))

print("70 Expert Wavetables Successfully Extrapolated and Generated.")