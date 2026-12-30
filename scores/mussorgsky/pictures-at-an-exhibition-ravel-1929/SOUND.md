# Promenade I · Inside our physical modeling instruments

[English](SOUND.md) · [日本語](SOUND.ja.md) · [简体中文](SOUND.zh-CN.md)

**[Listen with the 68-player seating chart and explore the physical models](https://sidodtv.github.io/public-music-score/physical-calculation-sound-source-en)**

[Compare with Microsoft GS Wavetable Synth on Windows · MP3 · 1:31 · 320 kbps](https://sidodtv.github.io/public-music-score/Promenade-Ravel-Windows-GS.mp3) · [Download MP3](https://raw.githubusercontent.com/sidodtv/public-music-score/main/docs/Promenade-Ravel-Windows-GS.mp3)

We recorded the 28 parts of [the same MIDI file](midi/01.mid) in two passes of 14 parts each and mixed the recordings. The first note starts at about 0.08 seconds in the GS recording and 3.48 seconds in the physical model. The tempo also differs. We kept the original timing of both performances.

**Concert film · 720p**　Turn on sound in the player to hear the orchestra.

https://github.com/user-attachments/assets/ab526cd1-8b33-49d1-bf91-6f914e50600b

[Download MP4 · 1080p · 112 MB](https://github.com/sidodtv/public-music-score/releases/download/pictures-ravel-promenade-v1.0/Promenade-Ravel-1080p.mp4) · [Release page](https://github.com/sidodtv/public-music-score/releases/tag/pictures-ravel-promenade-v1.0) · [Scores and downloads](README.md)

**Conductor and instrument guide (Japanese) · 720p**

The seating chart follows the virtual players’ performance data. Open circles indicate rests, filled circles indicate playing and diamonds mark vibrato. Gold represents strings, turquoise woodwinds and orange brass.

https://github.com/user-attachments/assets/4c821561-9b56-494c-b01d-6cf8bb647756

[Download MP4 · 1080p · 109 MB](https://github.com/sidodtv/public-music-score/releases/download/pictures-ravel-promenade-v1.0/Promenade-Ravel-Conductor-1080p.mp4)

The HinaTown Virtual Orchestra plays the opening 24 bars of Modest Mussorgsky’s *Pictures at an Exhibition*, orchestrated by Maurice Ravel. **We built the virtual instruments and synthesized the performance using physical models. We created the concert footage with MiniMax H3 through GenAPI.**

Before the first trumpet note reaches the listener, the virtual player is already supplying air. Pressure moves the lips, air enters the instrument and a pressure wave returns to the lips. The moment the tongue releases and the way the player supports the breath both affect the attack. We calculated this interaction in small time steps, without using recorded instrumental notes or an existing performance.

## Listen along

Times run from the beginning of the standalone MP4. Individual players enter slightly apart.

| Time | Bar | What to listen for |
|---|---|---|
| 00:03.48 | 1 | A solo trumpet. Listen to the attack settle into a steady tone. |
| 00:10.08 | 3 | Horns, trombones and tuba join the trumpets. Listen for the change in depth. |
| 00:30.03 | 9 | The strings take up the theme. Listen to the slight differences in bow changes and vibrato. |
| 00:33.65 | 10 | The woodwinds enter over eight plucks in the double basses. |
| 01:08.54 and 01:12.00 | 20 and 21 | The first violins move from a double stop to a higher note in the same bow stroke. |
| 01:22.62 | 24 | Beats widen. The low strings and the hall keep ringing just before the final chord. |

## 1 · From a written note to a player’s gesture

[The saved score](data/01.json) records onset, duration, instrument, voice and sounding pitch. Positions and lengths use eighth notes. Bar 1 has five quarter-note beats and bar 2 has six. The second bar starts at position 10 in the data and at about 6.475 seconds on the conductor’s clock.

We assigned a time to each beat and interpolated the positions in between. The 24 bars contain 139 quarter-note beats. In the final bar the interval between the last two beat onsets expands to about 0.88 seconds. Our 68 player profiles vary in response time, pitch tendency, breath management and vibrato as appropriate to the instrument.

The 1,665 score entries fall at 183 distinct onset positions. One verification step compares sets within an instrument and groups entries that share onset, duration and sounding pitch. That gives 1,612 distinct entries. A set comparison alone cannot tell us how many players double a note. [The transcription guide](TRANSCRIPTION.md) explains the optical checks and their limits.

## 2 · Brass, from the mouthpiece to the bell

For trumpet, horn, trombone and tuba, the model repeats this cycle 192,000 times per second.

1. The pressure difference between the mouth and the mouthpiece moves the lips. They have mass, a restoring force and damping. The model also lets the lips yield when they touch.
2. We calculate the flow through the opening and the air displaced by the moving lips separately. Narrowing the opening changes the flow even at the same blowing pressure.
3. The flow excites several resonances of the air column. Pressure returning to the inlet changes the next movement of the lips. This feedback sustains the oscillation.
4. Higher and lower pressure regions travel slightly differently toward the bell. The model approximates the steepening that strengthens upper harmonics, and the way the bell radiates sound into the hall.

During a connected change of fingering, the resonances move as the valves or slide travel. Modes shared by both notes retain their pressure and momentum. This helps a slurred transition sound different from a fresh articulation with the tongue.

### A measurement of the first note

![Spectrum of the opening trumpet note. The fundamental is about 391 Hz and the second harmonic near 783 Hz is slightly stronger.](performance/trumpet-spectrum.svg)

We decoded the released MP4 at 48 kHz, averaged the left and right channels over 3.600–3.950 seconds and subtracted the mean. We applied a Hann window to the 16,800 samples, padded with zeros and computed a 262,144-point FFT. Frequency runs left to right. The vertical scale shows amplitude relative to the strongest component at 0 dB.

The fundamental is about **391.3 Hz**. The strongest peak, **782.6 Hz**, is almost exactly twice that frequency. Following only the tallest peak would put the note an octave too high. We also check harmonic spacing and the waveform’s period. The graph includes the effects of the hall and AAC compression. Zero padding makes the peaks easier to locate, while the observation window remains 0.35 seconds long.

## 3 · Bow hair, fingertips and the body of a violin

For the **12 first violins**, bow hair pulls the string along until the contact slips. Across the width of the hair we track local sliding speed, frictional heating and the recent history of slip. The fingertip acts as a compliant, damped contact. Moving it changes the vibrating length of the string.

The strings drive the body through the bridge. The motion of the bridge then changes how the strings vibrate. We solve this interaction 768,000 times per second. The body has **674 modes**, each with its own frequency and decay. Differences in stiffness and losses affect both the motion returned to the strings and the sound radiated toward the audience.

**A double stop in bars 20 and 21** illustrates why the release matters. B-flat on the A string and G on the E string sound together. About 0.29 seconds later the player moves to a higher B-flat. If the lower B-flat has a strong second harmonic, the higher note can seem to arrive early. We coupled both fingers to the same wrist motion. After releasing pressure on the A string, the player keeps the fingertip lightly in contact for about 92 milliseconds to damp the remaining vibration.

The second violins, violas, cellos and basses use a separate string model running at 96,000 steps per second. For the **pizzicato in bar 10**, the plucking point forms the apex of a triangular displacement. The model releases the string from rest. Waves travel back and forth, with losses and frequency-dependent travel times. Listen to the brief attack give way to a lower, sustained resonance.

## 4 · Woodwind attacks and slurs

At 192,000 steps per second, the model couples the air column to the way the player blows. Flute and piccolo depend on the delay as the air jet reaches the edge of the embouchure hole. The clarinet has one moving reed. Oboe and bassoon have two opposing blades.

We approximate the effects of the bore and tone holes with a set of resonant modes. Through a slur the air column keeps vibrating while the fingering changes. For a fresh attack, the model prepares the internal state before the tongue releases. The player’s remaining breath also affects the next entrance.

## 5 · The hall and the film

We brought the instrument signals to 48 kHz and placed players across the stereo field by seat. We convolved their signals with calculated reflections from a virtual hall, adjusting the first 62 milliseconds of reflections separately from the later reverberation. The mix balances the sections and applies the same gain reduction to both channels at large peaks. The production master is stereo 48 kHz, 24-bit PCM. The MP4 carries AAC audio.

The **MiniMax H3** footage depicts fictional musicians. We adjusted valve and slide movements in selected brass shots. In bar 10 we measured finger motion in the direction of each pluck relative to the strings and retimed the eight gestures. In the finished film, we searched three frames on either side of each scheduled onset. The largest difference between peak motion and scheduled onset was about 17.7 milliseconds. This measures timing for those eight gestures. It does not establish exact finger contact or correct technique throughout the film.

## About the file

[Film release](https://github.com/sidodtv/public-music-score/releases/tag/pictures-ravel-promenade-v1.0) · [MusicXML](musicxml/01.musicxml) · [MIDI](midi/01.mid) · [Bar-to-page index](review/SourceMap.csv)

1920 × 1080 · 24 fps · 2,164 frames · H.264 · AAC 48 kHz · 112,121,115 bytes<br>
SHA-256 `c20dea565b64acaa95bb32495e5616eaa127cbc0c1e9a0a96eaf734ff86cd3d2`

The MIDI file is useful for editing the score. It cannot reproduce the internal state of these instruments, the individual gestures, the conductor’s timing and the picture lead-in on its own. The models use approximations. Musical readings, articulation, balance and phrasing include editorial choices.

Performance by the HinaTown Virtual Orchestra · Produced by [HinaTown](https://hinatown.com/) · Transcription by sidodtv

The [CC BY 4.0 grant](../../../LICENSE) covers the repository’s original contributions, including the transcription and this guide. It does not extend to the linked film or its soundtrack.
