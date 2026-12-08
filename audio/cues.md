# Simon the Cat - soundtrack cue sheet

All sound is original: synthesized in numpy/scipy by `sfx_gen.py` / `instruments.py`, placed by `sfx.py` / `music.py`, mixed by `mix.py`.
Voice = `voice/voice.wav`, gain only (no EQ, no compression, no pitch).

## Files
| file | content |
|---|---|
| `mix.wav` | final mix, 48 kHz, stereo, 24-bit, 2,960,450 samples = 61.676 s |
| `stem_voice.wav` / `stem_music.wav` / `stem_sfx.wav` | stems at mix gain (they sum to the mix before the master limiter) |

## Master loudness (own BS.1770-4 meter)
- Integrated **-14.0 LUFS**, true peak **-1.2 dBTP**, LRA 2.6 LU, max momentary -8.4 LUFS, max short-term -11.5 LUFS
- Stems: voice -13.9 LUFS, music -24.7 LUFS, sfx -32.9 LUFS (voice gain +6.40 dB, same gain on every stem)
- Master limiter (4x oversampled look-ahead, ceiling -1.2 dBTP): max gain reduction 4.57 dB, active (>0.1 dB) on 15.45 % of samples, >0.5 dB on 6.95 %

ffmpeg ebur128 cross-check:
```
Summary:
  Integrated loudness:
    I:         -14.0 LUFS
    Threshold: -24.1 LUFS
  Loudness range:
    LRA:         2.6 LU
    Threshold: -34.2 LUFS
    LRA low:   -15.3 LUFS
    LRA high:  -12.8 LUFS
  True peak:
    Peak:       -1.2 dBFS
```

## Voice on top: per-section loudness (LUFS, integrated per stem, at mix gain)
bed = music + sfx. margin = voice - bed (integrated over the section). speech median / p10 = median and 10th percentile of the 400 ms momentary margin (voice - bed) over windows centred on spoken words.

| section (shots) | time s | voice | music | sfx | bed | margin LU | speech median LU | speech p10 LU |
|---|---|---|---|---|---|---|---|---|
| hook | 0.00-3.25 | -11.2 | -20.8 | -35.4 | -20.7 | 9.5 | 8.5 | 5.8 |
| setting | 3.25-15.23 | -13.4 | -23.9 | -30.6 | -23.2 | 9.9 | 8.8 | 4.4 |
| action | 15.23-20.22 | -12.8 | -22.8 | -35.2 | -22.5 | 9.8 | 9.6 | 7.0 |
| burst (dropout) | 20.22-23.18 | -13.8 | -51.7 | -29.1 | -29.1 | 15.3 | 13.3 | 11.1 |
| return | 23.18-35.18 | -14.6 | -26.6 | -40.3 | -26.4 | 11.8 | 12.3 | 8.0 |
| bowl | 35.18-52.66 | -14.5 | -26.0 | -31.4 | -25.5 | 11.0 | 12.8 | 6.3 |
| consequence | 52.66-58.45 | -14.8 | -25.3 | -36.3 | -25.0 | 10.2 | 10.5 | 3.1 |
| callback | 58.45-61.68 | -15.9 | -27.3 | -36.6 | -26.8 | 10.9 | 9.8 | 5.9 |

## Music map (original march, Bb major, 120 bpm: quarter note = footfall)
Music target per section, LU under the voice (after a -3 dB speech duck keyed from words.json): hook -9.5, setting -10.5, action -10.0, return -12.0, bowl -11.5, consequence -10.5, callback -11.0. Applied section gains (dB): hook -10.2, setting -9.3, action -9.5, return -9.2, bowl -10.4, consequence -8.9, callback -12.9, dropout -9.5.

Rides (music only, dB): 2.90-3.25 s -3.0, 43.20-43.60 s -4.0, 60.60-61.10 s -3.0 - so quiet sentence-final words stay on top and the band blooms in the gaps after them.

| time s | frame | music |
|---|---|---|
| 0.00 | 0 | hook: theme A1-A2 tutti, 7 whistlers, tuba/after-beats/snare; snare fill 3.0-3.95 under 'thirty-three men climbed out.' |
| 4.45 | 134 | setting: theme A1-A2 light (glock + fife, tuba on 1/3, horns on 2/4, light snare) |
| 8.40 | 252 | full band: theme A3-A4 (cymbal) under eighteen safe dives, routine |
| 12.45 | 374 | action march: the next dive, then Falcon lowering and divers docking (theme repeats) |
| 19.30 | 579 | action: snare roll crescendo into the dead stop on the shell hit |
| 20.22 | 607 | DEAD STOP on the shell hit - music silent through the wounding, respectful |
| 23.20 | 696 | warm return: pad, soft low brass, vibes as medics tend Simon, trapped weeks, stores guarded |
| 35.30 | 1059 | analogy: music-box theme A1 over the tiny night watchman |
| 42.70 | 1281 | stalk, catch, Able Seacat, morale rounds, night escape: march returns, 6 whistlers |
| 52.26 | 1568 | DEAD STOP on escaped - held breath, then fame |
| 52.70 | 1581 | famous, fan mail, Dickin Medal: warm pad returns |
| 58.50 | 1755 | callback: smallest sailor, relaxed swung version, vibes, walking pizzicato bass, brushes |
| 61.25 | 1838 | final Bb chord on one rat at a time, rings out to the end |

## SFX events
Level convention: every EVENT has a naive level (LU vs the voice stem, as the event's max momentary loudness); applied = naive - 6 dB (standard mix rule) + distance/intensity offsets. BEDS are integrated loudness, not reduced. 'mix LUFS' = the event's max momentary loudness in the final mix (voice stem = -13.9 LUFS integrated).

| # | time s | frame | cue | what | naive LU | applied LU | mix LUFS | pan |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.000 | 0.0 | amb_farm (bed, integrated) | sea air: breeze, gulls, water (hook-Hong Kong-Yangtze) | -29 | -29.0 | -42.9 | +0.00 |
| 2 | 2.660 | 79.8 | medal_clink | Dickin Medal clink on promoted (hook) | -8 | -14.0 | -27.9 | +0.00 |
| 3 | 3.248 | 97.4 | family_murmur | Hong Kong dock murmur + gulls | -10 | -16.0 | -30.0 | +0.00 |
| 4 | 8.032 | 241.0 | warning_clank | below deck: hatch clank + rigging rattle as Simon hunts | -7 | -13.0 | -26.9 | +0.00 |
| 5 | 13.206 | 396.2 | cat_bell | captain cap bell (gentle, far) | -16 | -22.0 | -35.9 | +0.20 |
| 6 | 19.448 | 583.4 | exploded_hit | Yangtze sail: splash + cable clink | -6 | -12.0 | -25.9 | +0.00 |
| 7 | 20.224 | 606.7 | amb_blast (bed, integrated) | shellfire rumble bed (wounding, gentle, respectful) | -18 | -18.0 | -31.9 | +0.00 |
| 8 | 20.224 | 606.7 | doors_smash | shells tear in: splash + rumble (no voices) | -5 | -11.0 | -24.9 | +0.00 |
| 9 | 23.181 | 695.4 | amb_farm2 (bed, integrated) | warm sea air returns (medics-trapped-stores-escape-medal) | -30 | -30.0 | -43.9 | +0.00 |
| 10 | 26.834 | 805.0 | release_clank | Simon recovered: chain tap + brass clink | -10 | -16.0 | -29.9 | +0.00 |
| 11 | 35.178 | 1055.3 | squeeze_creak | stores creak under the night watchman | -9 | -15.0 | -28.9 | +0.00 |
| 12 | 38.418 | 1152.5 | hands_strain | watchman patrol: soft whoosh + creak | -10 | -16.0 | -29.9 | +0.00 |
| 13 | 42.698 | 1280.9 | fall_whistle | stalk and catch: whoosh + splash | -6 | -12.0 | -25.9 | +0.00 |
| 14 | 43.561 | 1306.8 | house_wreck | Simon catches Mao rat: strain whoosh + soft thud (gentle) | -5 | -11.0 | -24.9 | +0.00 |
| 15 | 43.561 | 1306.8 | impact_boom | catch moment: soft thud, then quiet | -12 | -18.0 | -31.9 | +0.00 |
| 16 | 49.750 | 1492.5 | empty_swell | night escape swell downriver | -10 | -16.0 | -29.9 | +0.00 |
| 17 | 52.264 | 1567.9 | empty_pop | escaped: pop + relief | -5 | -11.0 | -24.9 | +0.00 |
| 18 | 52.659 | 1579.8 | chickens_gone | dockside murmur, Simon famous | -13 | -19.0 | -33.2 | +0.00 |
| 19 | 52.659 | 1579.8 | survived_clank | Dickin Medal: quiet brass clanks | -11 | -17.0 | -30.9 | +0.00 |
| 20 | 58.455 | 1753.6 | crater_steps | deck steps, smallest sailor | -16 | -22.0 | -35.9 | +0.00 |
| 21 | 59.255 | 1777.6 | theatre_step | quiet deck step 2/3, one rat at a time | -16 | -22.0 | -35.9 | +0.20 |
| 22 | 60.055 | 1801.7 | theatre_step | quiet deck step 3/3, one rat at a time | -16 | -22.0 | -35.9 | +0.00 |
| 23 | 60.776 | 1823.3 | final_chime | soft triangle chime on the final chord | -12 | -18.0 | -31.9 | +0.30 |
