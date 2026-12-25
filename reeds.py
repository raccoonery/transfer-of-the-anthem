"""A six-note call passed between a reed and a little glass wheel.
Render files, never play to the room. One letter is one clock pulse.
"""
from pathlib import Path
import json, numpy as np
from scipy.io.wavfile import write
from scipy.signal import butter,sosfilt
P=Path(__file__).resolve().parent
fs=32000; pulse=.295; pickup=.31
j=json.loads((P/'flower-census.json').read_text()); events=[]
mel=[(69,1.25),(71,.5),(69,1.25),(65,.95),(64,.55),(62,1.50)]
assert abs(sum(d for n,d in mel)-6)<1e-8
for phase,word in enumerate(j['words']):
    N=int((pickup+(len(word)+3.8)*pulse)*fs); dry=np.zeros((N,2));rng=np.random.default_rng(1337+phase)
    for voice,asset in enumerate(['gpt-oss','gemma3']):
        tokens=j['assets'][asset]['readings'][phase]['tokens'];offset=0
        for raw in tokens:
            sl=raw.lstrip('Ġ▁');long=len(sl)>8
            notes=(mel if sl=='anthem' else [(50 if long else 57 if sl=='chrys' else 53 if sl=='um' else 62,len(sl))]);on=offset
            for midi,beats in notes:
                attack=.115 if long else .018 if voice else .027
                length=pulse*beats; t=np.arange(int(fs*(length+.07)))/fs
                hz=440*2**((midi-69)/12); air=(.0008 if voice else .0016)*np.sin(2*np.pi*(4.5 if voice else 5.4)*t)*np.minimum(1,t/.17)
                angle=2*np.pi*np.cumsum(hz*(1+air))/fs
                env=np.minimum(1,t/attack)**.85*np.clip((length+.035-t)/(.09 if long else .065),0,1)**1.7
                if voice: # struck glass, plus a friction bow to carry the long note
                    signal=(.57+.32*np.exp(-2*t))*np.sin(angle)+.32*np.exp(-2.9*t)*np.sin(2.011*angle)+.12*np.exp(-4*t)*np.sin(4.10*angle)+.11*np.sin(3*angle)
                    signal*=.9+.1*np.cos(2*np.pi*1.7*t)
                else: # reed, odd formants, perceptible breath on starting a new pipe
                    signal=sum(np.sin(angle*k+.1*k)*gain for k,gain in enumerate([0,.70,.15,.31,.09,.12,.045,.08,.025,.04]) if k)
                    hiss=sosfilt(butter(2,[1100,3500],fs=fs,btype='bandpass',output='sos'),rng.normal(size=t.shape));signal+=.16*hiss*np.exp(-t*23)
                sample=.32*env*signal*(.72 if long else 1);pos=int(fs*(pickup+on*pulse)); pan=(.89,.40) if voice==0 else (.38,.92)
                dry[pos:pos+len(t),:]+=sample[:,None]*pan
                events.append(dict(word=word,voice=asset,token=sl,midi=midi,pulse=on,duration=beats));on+=beats
            offset+=len(sl)
        assert offset==len(word)
    # Two early return paths, crossing channels, and three increasingly faint wall taps.
    room=dry.copy()
    for sec,gain in [(.074,.14),(.129,.09),(.214,.053),(.281,.034),(.379,.018)]:
        k=int(fs*sec);room[k:]+=gain*dry[:-k,::-1]
    peak=np.max(np.abs(room)); assert 0.05<peak<.95,peak
    write(P/(word+'.wav'),fs,(room*32767).astype('<i2'))
    print(word,len(room)/fs,'s',round(peak,3),'peak')
(P/'score.json').write_text(json.dumps({'pulse_seconds':pulse,'pickup_seconds':pickup,'events':events},indent=1)+'\n')
