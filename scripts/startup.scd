(
s.options.sampleRate = 44100;
s.options.memSize = 65536;
s.options.numBuffers = 1024;

s.waitForBoot({
    ~maxVoices = 16;
    ~activeVoices = Dictionary.new;
    ~fxBus = Bus.audio(s, 2);

    // Load Wavetables
    ~bufs = PathName("/home/pi/wavetables/").entries.collect({ |f| Buffer.read(s, f.fullPath) });

    SynthDef(\vectorSynth, {
        |out=0, gate=1, freq=440, amp=0.3,
        posA=0, posB=1, posC=2, posD=3, vecX=0.5, vecY=0.5,
        fmAmt=0, subType=0, subMix=0,
        lfo1Rate=1, lfo1Skew=0.5, lfo1Shape=0,
        cutoff=1200, reso=1, atk=0.01, dec=0.3, sus=0.5, rel=0.2|

        var env, lfo1, lfoPhasor, oscs, finalOsc, sub, filter;

        // --- ENVELOPES & LFO ---
        env = EnvGen.kr(Env.adsr(atk, dec, sus, rel), gate, doneAction: 2);
        lfoPhasor = LFSaw.kr(lfo1Rate, 1).range(0, 1);
        lfo1 = Select.kr(lfo1Shape, [
            SinOsc.kr(lfo1Rate),
            lfoPhasor.bilin(lfo1Skew, 0, 1, 0, 0.5, 1),
            (lfoPhasor > lfo1Skew).asFloat * 2 - 1,
            LFNoise1.kr(lfo1Rate)
        ]);

        // --- OSCILLATORS & FM ---
        oscs = [posA, posB, posC, posD].collect({ |p| VOsc.ar(p.clip(0, ~bufs.size-1), freq) });
        // FM Logic: Osc D -> C -> B -> A
        finalOsc = VOsc.ar(posA.clip(0, ~bufs.size-1), freq + (oscs[1] * fmAmt * 500));

        // --- FILTER ---
        sub = Select.ar(subType, [SinOsc.ar(freq/2), LFTri.ar(freq/2), LFPulse.ar(freq/2), WhiteNoise.ar()]);
        filter = RLPF.ar(finalOsc + (sub * subMix), cutoff.clip(20, 18000), reso.linlin(0, 127, 1, 0.01));

        Out.ar(out, Pan2.ar(filter * env * amp, 0));
    }).add;

    SynthDef(\masterProc, { |in, out=0, revMix=0.2, revSize=0.5, thresh=0.7, ratio=4, gain=1.2|
        var sig = In.ar(in, 2);
        var wet = FreeVerb.ar(sig, 1.0, revSize, 0.5);
        var dyn = Compander.ar((sig*(1-revMix))+(wet*revMix), sig, thresh, 1, 1/ratio, 0.01, 0.1) * gain;
        Out.ar(out, Limiter.ar(dyn, 0.98));
    }).add;

    s.sync;
    ~fx = Synth.tail(s, \masterProc, [\in, ~fxBus]);
    MIDIClient.init; MIDIIn.connectAll;

    // MIDI Note Handlers
    MIDIFunc.noteOn({ |vel, num|
        if(~activeVoices.size >= ~maxVoices) { ~activeVoices.keys.asArray.first.set(\gate,0); ~activeVoices.removeAt(~activeVoices.keys.asArray.first); };
        ~activeVoices[num] = Synth(\vectorSynth, [\out, ~fxBus, \freq, num.midicps, \amp, vel/127*0.4]);
    });
    MIDIFunc.noteOff({ |vel, num| ~activeVoices[num].set(\gate, 0); ~activeVoices.removeAt(num); });

    // CC MATRIX HANDLER (0-127 MIDI CC Mapping)
    MIDIFunc.cc({ |val, num|
        case
        { num == 22 } { ~activeVoices.do(_.set(\posA, val)) }
        { num == 23 } { ~activeVoices.do(_.set(\fmAmt, val.linlin(0,127,0,1))) }
        { num == 24 } { ~activeVoices.do(_.set(\cutoff, val.linexp(0,127,50,15000))) }
        { num == 25 } { ~fx.set(\revMix, val.linlin(0,127,0,1)) };
    });
});
)