import json, os
folder = "/home/pi/presets"
os.makedirs(folder, exist_ok=True)

def create_full_patch(name, oscs=[1,1,1,1], fm=0, cut=100, res=20, sub=[0,0], matrix=None):
    if matrix is None: matrix = [[0, 0, 64, 0] for _ in range(20)]
    return {
        "name": name.ljust(11)[:11],
        "page": 0, "focus": 0, "char_idx": 0,
        "p": {
            "osc_morph": oscs,        # Waves A, B, C, D
            "osc_edit": [0, fm, sub[0], sub[1]], # Pos, FM, SubType, SubMix
            "filter": [cut, res, 0, 0],
            "reverb": [30, 64, 40, 80],
            "dyn": [75, 64, 85, 127],
            "matrix": matrix
        }
    }

# --- 32 EXPERT PATCHES ---
p = {}

# 0-7: ANALOG & SUB (Using Waves 01-04)
p[0] = create_full_patch("POWER SAW",  [2,2,2,2], cut=90, res=30)
p[1] = create_full_patch("DEEP SUB",   [1,1,1,1], cut=30, res=80, sub=[2, 80])
p[2] = create_full_patch("RESONANCE",  [4,4,4,4], cut=15, res=115)
p[3] = create_full_patch("SYNC LEAD",  [63,63,63,63], fm=40, cut=80)
p[4] = create_full_patch("VOX HUMANA", [36,37,36,37], cut=60, res=40)
p[5] = create_full_patch("WAVEFOLD",   [56,57,56,57], cut=45, res=20)
p[6] = create_full_patch("DIRTY SAW",  [68,69,68,69], cut=75)
p[7] = create_full_patch("MELLOW TRI", [4,4,4,4], cut=55, res=10)

# 8-15: FM & DIGITAL (Using Waves 06-15, 51-55)
p[8] = create_full_patch("ICE BELL",   [6,7,8,9], fm=50, cut=110)
p[9] = create_full_patch("GLASSY",     [10,11,10,11], fm=65, cut=100)
p[10]= create_full_patch("GENESIS BAS", [51,52,51,52], fm=95, cut=45, res=60)
p[11]= create_full_patch("TINE EP",    [16,17,16,17], fm=25, cut=90)
p[12]= create_full_patch("METALLIC",   [59,60,61,62], fm=85)
p[13]= create_full_patch("FM DRONE",   [64,65,66,67], fm=40, cut=30)
p[14]= create_full_patch("CRYSTAL",    [8,12,8,12], fm=60, cut=120)
p[15]= create_full_patch("PIPE ORGAN", [38,39,38,39], cut=80)

# 16-23: ARCADE & CONSOLE (Using Waves 41-50)
p[16]= create_full_patch("NES LEAD",   [45,46,45,46], cut=127) # Open filter
p[17]= create_full_patch("ATARI NOIS", [41,42,41,42], cut=35, res=105)
p[18]= create_full_patch("NES TRI",    [44,44,44,44], cut=127)
p[19]= create_full_patch("SNES WARM",  [47,48,49,50], cut=50)
p[20]= create_full_patch("ARCADE PERC", [42,45,42,45], cut=80, res=90)
p[21]= create_full_patch("8BIT PLUCK", [2,46,2,46], cut=100)
p[22]= create_full_patch("FM SLAP",    [53,54,53,54], fm=110, cut=65)
p[23]= create_full_patch("PULSE WIDTH", [45,46,45,46], cut=120)

# 24-31: THE PIANO SUITE (Using Waves 16-25)
p[24]= create_full_patch("GRAND PIANO", [16,17,18,19], cut=110)
p[25]= create_full_patch("BRIGHT PIAN", [16,20,16,20], cut=127)
p[26]= create_full_patch("HONKY TONK", [16,68,16,68], cut=100, fm=15)
p[27]= create_full_patch("GHOST PIANO", [16,25,16,25], cut=60, res=30)
p[28]= create_full_patch("TINE PIANO", [18,51,18,51], fm=20, cut=90)
p[29]= create_full_patch("DETUNED PNO", [16,16,17,17], fm=5, cut=85)
p[30]= create_full_patch("PIANO PAD",  [16,16,28,29], cut=70)
p[31]= create_full_patch("EP MORPH",   [19,20,53,53], fm=35, cut=95)

for i in range(32):
    with open(f"{folder}/patch_{i}.json", 'w') as f:
        json.dump(p[i], f)

print("32 Expert 16-bit patches generated and saved to /home/pi/presets/")