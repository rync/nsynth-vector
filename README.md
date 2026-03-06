# nsynth-vector

Repurposing Google Creative Lab's Open NSynth Super to be a powerful budget polyphonic vector synthesizer.

## 1. System Overview

The **nsynth-vector** is a 16-voice polyphonic synthesizer built upon the [Google Creative Labs' Open NSynth Super](https://github.com/googlecreativelab/open-nsynth-super) hardware. It replaces the original Magenta-based neural synthesis engine with a deterministic, high-performance **Vector Wavetable & FM Engine** written in SuperCollider, managed by a Python-based control bridge.

## 2. Architecture & Signal Path

### 2.1 Oscillator Layer

* **Wavetable Engine:** 16-bit PCM, 44.1kHz, 1024-sample mono buffers.
* **Vector Synthesis:** Bilinear interpolation between four user-selected wavetables (A, B, C, D) using a 2D coordinate system.
* **Sub-Oscillator:** Independent sub-layer with 5 selectable waveforms (Sine, Tri, Square, Pulse, Noise) and variable mix depth.

### 2.2 Modulation Layer (4-Node FM)

* **Sequential FM:** A chain of four operators where Operator D modulates C, C modulates B, and B modulates the Carrier (A).
* **Modulation Matrix:** 20 slots for routing internal and external sources (LFOs, Envelopes, MIDI CC) to 28 internal parameters.

### 2.3 Processing Chain

* **Filter:** State-variable filter (SVF) with 12dB/octave Low Pass, High Pass, and Band Pass modes.
* **Effects:** Parallel stereo reverb with variable damping and room size.
* **Mastering Stage:** A "Glue" compressor followed by a hard-limiting safety ceiling (0.98 dBFS) to prevent digital clipping on the Pi's DAC.

---

## 3. Hardware Interfacing

### 3.1 Control Mapping (I2C & MIDI)

| Component | Communication | Function |
| --- | --- | --- |
| **Teensy 3.2** | USB-MIDI | Polls 6 physical encoders; sends CC 20-25 to Pi. |
| **Touchpad** | I2C | Generates X/Y coordinates for vector morphing. |
| **OLED (SSD1306)** | I2C | Renders 8-page UI via Python PIL library. |
| **RPi 3B CPU** | System Bus | Handles real-time audio (SuperCollider) and UI logic. |

### 3.2 Software Logic

* **Soft-Takeover:** A value-matching algorithm that prevents parameter "jumps" when switching pages by requiring physical knob alignment with stored software values.
* **JSON Persistence:** Full-state serialization of all 28+ parameters, including 11-character custom naming strings.

---

## 4. Resource Utilization (Target: RPi 3B)

* **CPU (Audio):** 65% – 85% (Optimized via 44.1kHz sample rate).
* **Memory:** ~400MB total (Wavetable buffers are stored in RAM for zero-latency seeking).
* **Storage:** Minimal (<50MB for OS scripts and thousands of presets).

---

## 5. Operational Modes

* **Performance Mode:** Real-time knob-per-function access to all primary synthesis parameters.
* **Library Mode:** Page 8 (Global) allows for loading/saving patches and a safe system shutdown to protect microSD card integrity.