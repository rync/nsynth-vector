# 📂 1\. Directory Structure

Before running the scripts, create the following environment on your Raspberry Pi:

Bash

```
sudo apt-get update && sudo apt-get install -y supercollider-server sc3-plugins python3-pip libasound2-dev
pip3 install adafruit-circuitpython-ssd1306 mido python-rtmidi Pillow
mkdir -p /home/pi/wavetables /home/pi/presets /home/pi/scripts
sudo systemctl disable nsynth --now
```

--- 
**The Directory Structure**

| File Path | Purpose                                     |
|--------|---------------------------------------------|
|/home/pi/scripts/generate_waves.py| Generates 70 16-bit expert wavetables.      |
|/home/pi/scripts/generate_presets.py| Generates 32 hand-tuned factory patches.    |
|/home/pi/ui/display_bridge.py| Python UI, MIDI routing, and System logic.  |
|/home/pi/engine/startup.scd| The SuperCollider Audio Engine (LFOs/Envs). |
|/home/pi/wavetables/| Folder where .wav files are stored.         |
|/home/pi/presets/| Folder where .json patches are stored.      |

---

# 🎛️ 2\. Hardware Firmware (PCB\_Controller.ino)

**Target:** Teensy 3.2 (Internal NSynth PCB Microcontroller).

**Connection:** Rear Micro-USB port.

**IDE Settings:** Board: Teensy 3.2/3.1 | USB Type: Serial \+ MIDI.

Using Teensyduino (or similar), flash `scripts/PCB_Controller.ino` to the on-board microcontroller using the microusb port on the mainboard PCB.

---

# 🌊 3\. Extrapolated Wavetable Generator (generate_waves.py)

This script generates all **70 expert waveforms** in 16-bit PCM format, optimized for the Pi 3B.

Copy `scripts/generate_waves.py` to `/home/pi/scripts` on the Raspberry Pi.

---

# 💾 4\. Factory Library Generator (generate_presets.py)

This script populates 32 slots with unique parameters, vector positions, and custom naming.

Copy `/scripts/generate_presets.py` to `/home/pi/scripts` as well.

---

# 🖥️ 5\. UI Bridge & System Logic (display_bridge.py)

This script manages the OLED, the **Soft-Takeover**, and **Character-by-Character Naming**.

Upload `scripts/display_bridge.py` to `/home/pi/ui`

---

# 🔊 6\. Audio Engine (startup.scd)

**Path:** /home/pi/engine/startup.scd.

Locked to **44.1kHz** for stability.

Upload `scripts/startup.scd` to `/home/pi/engine`

---

# 🚀 7\. Final Installation Commands

Bash

### Update Pi
```
# 1. Update and install core libraries
sudo apt-get update
sudo apt-get install -y supercollider-server sc3-plugins python3-pip cmake build-essential
pip3 install adafruit-circuitpython-ssd1306 mido python-rtmidi Pillow

# 2. Setup the directory structure
mkdir -p /home/pi/wavetables /home/pi/presets /home/pi/scripts /home/pi/ui /home/pi/engine
sudo chown -R pi:pi /home/pi/presets
chmod 755 /home/pi/presets

# 3. Disable the original NSynth engine to free up the CPU
sudo systemctl stop nsynth
sudo systemctl disable nsynth
```

### Run Generators 
```
python3 /home/pi/scripts/generate\_waves.py  
python3 /home/pi/scripts/generate\_presets.py
```

### Set Autostart (crontab \-e)  
Run crontab -e and append these lines to ensure the synth boots automatically:
```
@reboot python3 /home/pi/ui/display\_bridge.py &  
@reboot sclang /home/pi/engine/startup.scd &
```