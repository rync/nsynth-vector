import mido, board, busio, adafruit_ssd1306, time, os, json
from PIL import Image, ImageDraw, ImageFont

i2c = busio.I2C(board.SCL, board.SDA);
oled = adafruit_ssd1306.SSD1306_I2C(128, 64, i2c);
font = ImageFont.load_default()
CHARS = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*"
PAGES = ["OSC MORPH", "OSC EDIT", "LFO EDIT", "FILTER", "MOD MATRIX", "REVERB", "DYNAMICS", "GLOBAL"]

state = {"page": 0, "name": "NEW PATCH  ", "char_idx": 0, "slot": 0, "action": 0,
         "p": {"osc_morph": [1, 1, 1, 1], "osc_edit": [0, 0, 0, 0], "filter": [127, 20, 0, 0],
               "reverb": [30, 64, 40, 80], "dyn": [75, 64, 85, 127], "matrix": [[0, 0, 64, 0] for _ in range(20)]}}


def save_patch():
    with open(f"/home/pi/presets/patch_{state['slot']}.json", 'w') as f: json.dump(state, f)


def load_patch():
    path = f"/home/pi/presets/patch_{state['slot']}.json"
    if os.path.exists(path):
        with open(path, 'r') as f: state.update(json.load(f))


def draw_ui():
    img = Image.new("1", (128, 64));
    d = ImageDraw.Draw(img)
    d.text((0, 0), f"PAGE: {PAGES[state['page']]}", font=font, fill=255)
    d.text((0, 12), f"PATCH: {state['name']}", font=font, fill=255)

    if state['page'] == 7:  # GLOBAL / NAMING
        d.text((0, 25), f"EDIT CHAR: {state['name'][state['char_idx']]}", font=font, fill=255)
        d.text((0, 40), f"ACT: {['LOAD', 'SAVE', 'INIT', 'OFF'][state['action']]} SLOT: {state['slot']}", font=font,
               fill=255)
    oled.image(img);
    oled.show()


with mido.open_input(mido.get_input_names()[0]) as inport:
    for msg in inport:
        if msg.type == 'control_change':
            if msg.control == 20:
                state['page'] = msg.value % 8
            elif 22 <= msg.control <= 25:
                idx = msg.control - 22
                if state['page'] == 7:
                    if idx == 0: state['char_idx'] = int(msg.value / 12)
                    if idx == 1:
                        c_list = list(state['name'])
                        c_list[state['char_idx']] = CHARS[int(msg.value / 2.8)]
                        state['name'] = "".join(c_list)
                    if idx == 2: state['slot'] = int(msg.value / 4)
                    if idx == 3: state['action'] = int(msg.value / 32)
                if msg.control == 25 and msg.value == 127 and state['page'] == 7:
                    if state['action'] == 0: load_patch()
                    if state['action'] == 1: save_patch()
                    if state['action'] == 3: os.system("sudo poweroff")
            draw_ui()