# Making *Pictures at an Exhibition* · From a note on the page to a frame on screen

[English](PRODUCTION.md) · [日本語](PRODUCTION.ja.md) · [简体中文](PRODUCTION.zh-CN.md)

[Score and films](README.md) · [Source edition and transcription](TRANSCRIPTION.md) · [How the instruments work](SOUND.md) · [Listen with the seating chart](https://sidodtv.github.io/public-music-score/physical-calculation-sound-source-en)

Look for the opening trumpet note of *Promenade I* in the spectrum of the recording. The tallest peak is near 783 Hz. The score calls for a note at about 391 Hz, half that frequency. Did the player miss the note?

The strongest component was the second harmonic. We ran into a similar puzzle when transcribing the score. Two consecutive rows in the data can be identical, yet a close look at the printed music reveals two distinct noteheads.

The HinaTown Virtual Orchestra performed the complete suite by Modest Mussorgsky in Maurice Ravel’s orchestration. These notes trace **how we spotted potential errors and decided what to change** using specific bars and the results of our checks.

## 1 · Find the same note in the score, the performance and the film

Watch the [conductor and instrument guide for *Promenade I*](README.md) at **00:33.65**. As the woodwinds enter, the double basses pluck eight notes beneath them. Here is how to find those eight notes in each source.

| Question | Where to look | What to check |
|---|---|---|
| Where is the passage on the page? | [Bar-to-page index](review/SourceMap.csv) | Section 01, bar 10. The bottom staff on printed page 2, page 3 of the PDF. |
| Which notes do the basses play? | [Event list](data/Events.csv) | Count the header as line 1 and filter lines 337–454 for instrument code `k`. The third note is written as D-flat. Its sounding pitch corresponds to MIDI note 37. |
| When do the notes sound? | [Section 01 data](data/01.json) | The bar starts 100 eighth notes into the section. Use the conductor’s beat times and the opening pause to convert the position to seconds. |
| When does the finger move? | [Film and measurement method](SOUND.md) | Track the speed of the finger relative to the string in the direction of the pluck, frame by frame. |

A timestamp alone becomes hard to use after a tempo change. We record the section, bar, position within the bar, instrument, voice and note index. Keeping the film version and timestamp alongside them lets us find the same passage after an edit.

In this project, the CSV measures onsets from the start of each bar and the JSON measures them from the start of each section. Column 4 in the CSV gives the bar number within the section. Pair it with the section number when using the index.

## 2 · Resolve recognition discrepancies against the printed score

Ravel’s orchestration appeared in 1929. We transcribed the undated Boosey & Hawkes reprint, plate **B. & H. 17841**. The [source record](TRANSCRIPTION.md) gives the plate number, the mapping between PDF and printed pages, and a checksum for the file. A different edition may put the same passage on a different page.

We read the staves, entered the notes at sounding pitch and compared them with noteheads detected independently in the page images. We made that comparison for each instrument in each bar. Optical music recognition (OMR) helped us choose passages to revisit. Even when notehead positions agree, errors can remain in durations, the scope of an accidental, ties, voice assignments and the number of noteheads at the same pitch.

| Review entry | What the page showed | Our decision |
|---|---|---|
| [971](review/Review-2386.csv) · Viola, bar 491 of the suite | Two noteheads at the same height touch in a pizzicato chord. We read the natural sign as applying to both. | Keep both A naturals. In [section 10](data/10.json), entries 1,691 and 1,692 of `notes`, counting from 1, each carry MIDI note 69. |
| [177](review/Review-2386.csv) · Timpani, bar 99 of the suite | The flat is not repeated. We checked the preceding tuning instruction and other parts playing the same figure. | Retain E-flat and record that another reading is possible. |

Of the [2,386 instrument and bar combinations initially flagged](review/Review-2386.json), we changed 421 and kept our reading in 1,965. Another 124 changes, including related passages, brought the total to 545. A [second comparison](review/Optical.csv) found discrepancies in 2,351 of 8,194 combinations. These figures alone cannot tell us the accuracy of the transcription. Recording the evidence lets another reader revisit each decision.

### Try counting notes that coincide

Run this example from the directory containing these notes. It takes four fields from the opening 24 bars of the suite, grouping notes by instrument, onset, duration and sounding pitch.

```python
import json
from collections import Counter
from pathlib import Path

notes = json.loads(Path("data/01.json").read_text(encoding="utf-8"))["notes"]
counts = Counter((n[2], n[0], n[1], n[4]) for n in notes)
print(len(notes), len(counts), sum(c - 1 for c in counts.values()))
# 1665 1612 53
```

Collapsing rows that agree on those four fields would lose 53 entries. Some are different voices playing in unison. When checking two versions, we first compare **how many times each combination occurs**, then inspect voices and playing techniques where the counts differ. The [verification records for all 15 sections](review/Verification.csv) total 40,346 note rows. Joining 12 continuations of tied notes gives 40,334 attacks. We handle ties separately from the check for repeated rows.

## 3 · Separate tempo, player response and the onset of sound

The first two bars of *Promenade I* have five and six beats respectively. Bar 2 begins at position 10 in the JSON, five quarter notes into the music, about 6.475 seconds into the standalone film. All three coordinates describe the same point.

- **The conductor** sets the beat times everyone shares. When shaping a large tempo change, we examine the spacing of adjacent beats across the whole phrase. In bar 24, the last two beats start about 0.88 seconds apart. We listen to the beats leading into and out of that stretch as well.
- **Players** respond slightly ahead of or behind the common beat. They also need time to prepare a bow change or breathe. We check assignments and instrument changes across the 68 seats so that one player never has to play two wind instruments at once.
- **An instrument** takes time to produce a clear tone after a gesture begins. We record the start of finger movement, the first audible sound and the peak in level separately.

If the pulse feels jerky, first listen to the underlying beat without the individual timing variations. If it flows smoothly, restore player responses and instrument attacks one at a time. This helps locate where the unevenness begins before changing the tempo of the whole piece.

## 4 · Trace an unexpected sound to an individual player

In early trials, we sometimes heard a squeal in the ensemble or what sounded like a single player suddenly dropping to a low note. We switched between the full ensemble, one section and one player over the same short passage. We started just before the attack and listened through the decay. A sound buried in the ensemble could be obvious in a solo track.

| What you hear | First check | What to try next |
|---|---|---|
| One player suddenly drops in pitch | Compare the stored note, the sounding pitch after transposition and the instructions sent to that seat. | Look for double stops or divisi in the score. If the assignment is correct, inspect the stopping position and the instant of the string crossing. |
| Only the attack sounds rough | Compare the instant before the onset with the first 2 seconds. For short notes, isolate the next attack. | Vary the sequence of bow contact, bow speed and pressure one at a time. For winds, try the timing of the tongue release and the breath pressure. |
| Each note sounds like a separate keystroke | Compare amplitude, period and harmonic continuity across the transition. | Check how finger motion, bow direction and vibration remaining in the string or air column carry into the next note. |
| Notes sound distant and run together | Listen at the same point with and without the hall. | If the direct signal still blurs, check the instrument’s decay. If the effect appears only with the hall, examine early reflections and late reverberation separately. |

### The B-flat that seemed to arrive early

At **01:08.54 and 01:12.00** in the standalone film, in bars 20 and 21, the first violins play B-flat on the A string and G on the E string together. About 0.29 seconds later they move to a higher B-flat. The second harmonic of the lower B-flat has the same frequency as the new note. If the lower note rings too strongly, the next one seems to arrive early.

We gave both fingers of the double stop the same wrist motion. After easing the pressure on the A string, we kept the finger pad lightly in contact for about 92 milliseconds to damp the vibration. **How the preceding note ends** mattered as much as how the next one begins. We chose that duration for this particular double stop.

## 5 · Choose what to model for each instrument

We built physical models to generate the performance without using recordings of individual notes. When comparing model settings, we keep the notes, players, onset times, listening interval and playback level the same.

| Instruments | What we calculated | What we listened for |
|---|---|---|
| The 12 first violinists in *Promenade I* | Bow hair friction against the string, left-hand contact and forces travelling both ways between string and bridge. We updated the string–bridge interaction 768,000 times per second and represented the body with 674 vibration modes. | Initial bow noise, string crossings, continuity between notes and the decay after a finger lifts. |
| Other strings in the same section of the suite | An ensemble model running at 96,000 updates per second. For pizzicato we displaced the string into its plucked shape and released it from rest. | The difference between the onset of a sustained bowed note and the instant of a pluck. |
| Woodwinds and brass | At 192,000 updates per second, we modeled the air jet at the flute’s edge, the motion of single and double reeds, or the interaction between the brass player’s lips and pressure inside the bore, as appropriate. | Whether the note speaks with gentle breath, jumps to an unintended harmonic when played loudly or dips during a slur. |
| Percussion, harp and related instruments | We approximated strikes and plucks with components that decay at different rates across frequencies. | The balance between the initial impact and the ringing that follows. |

These rates describe the calculations inside the models. We mixed the results to a 48 kHz, 24-bit stereo master. In the opening Promenade we separated the first 62 milliseconds of hall reflections from the later reverberation so that we could judge clarity and sustain independently.

## 6 · Check spectral peaks against the waveform period

![Spectrum of the opening trumpet note. The second harmonic near 783 Hz is stronger than the fundamental near 391 Hz.](performance/trumpet-spectrum.svg)

Back to the opening trumpet. We decoded the standalone MP4 at 48 kHz and took a 0.35-second excerpt from 3.600 to 3.950 seconds. We averaged the left and right channels and applied a Hann window. The fundamental was about 391.3 Hz and the strongest component was about 782.6 Hz. The following checks help avoid an octave error.

1. Use the sounding pitch in the score to estimate where the fundamental should lie.
2. Divide the frequency of the strongest peak by the expected fundamental. Check whether the other harmonics are spaced by the fundamental frequency.
3. Shift the waveform against a copy of itself in small steps and look for close matches. At 391.3 Hz, one period is about 2.56 milliseconds.
4. Examine the attack, the steady portion, the transition to the next note and the decay separately. Compare each with what you hear.

Short windows reveal changes across a transition. Longer windows containing several cycles help measure low pitches. In an ensemble another instrument can play the same pitch, so check the individual player’s direct signal where possible. The plot above comes from the distributed film and includes the effects of the hall and audio compression.

## 7 · Count gestures in the film and check their timing

We created the concert footage with MiniMax H3 through GenAPI. For each shot we specified the instrument, posture, hand to show, camera angle and movement. We compared the resulting fingering and slide movements with the score and made further edits to selected shots.

For the **eight double bass plucks**, we looked three frames before and after each onset to find when the finger moved fastest relative to the string in the direction of the pluck. At 24 fps, a frame lasts about 41.7 milliseconds. In the finished shot the largest difference between peak movement and the onset in the performance data was about 17.7 milliseconds. That measurement covers the timing of those eight gestures. Whether the finger made proper contact with the string and whether every musician used the right fingering require separate checks.

For another piece, match each observed gesture to at most one note. Count both notes with no corresponding gesture and movements left over. On trumpet and horn, watch which fingers press and release the valves. On trombone, check the direction and final position of the slide. A brass player can change pitch with the same fingering, so a finger movement for every note can look unnatural.

In wide shots, first check the number of players, seating by instrument, instrument lengths and continuity between cuts. Measuring edge detail helps find shots that may be blurry. A fade or an out-of-focus background can also lower the score. Inspect faces, hands and music stands at higher magnification in the surrounding frames.

## 8 · Show which parts of the guide come from measurements

The guide to the complete suite overlays the conductor’s tempo and dynamics, activity at 68 seats, instrument diagrams and a spectrum. Each display has its own source.

- **The conductor and seating chart** use the saved performance instructions. A seat goes dark during a rest even if the sound still lingers in the hall.
- **The diagrams** explain how the instruments produce sound. We used 22 types of diagrams and placed 144 explanations along the performance timeline.
- **The spectrum** comes from the actual stereo sound. We centered an 8,192-sample Hann window on each video frame and averaged the power spectra of the two channels. Each display spans about 171 milliseconds of sound, too long to pinpoint finger contact.

The complete film runs 33 minutes 48.75 seconds at 1920 × 1080 and 24 fps. Of its 48,690 frames, 48,402 cover the performance. In each of those frames we checked whether each of the 68 seats lit up when the performance data indicated it should. All 3,291,336 checks passed. This verifies the seating chart. The musicians’ movements in the underlying footage need the separate checks described above.

To keep the sound identical in the standard and annotated films, we copied the AAC audio stream after compositing the video. We reopened the exported MP4 and confirmed that the payloads and timing information matched for all 95,099 audio packets.

## What to keep for the next production

| Stage | What to save | What you can check later |
|---|---|---|
| Transcription | Source edition, checksum, page index, counts of coincident notes, evidence for decisions and unresolved readings. | Does the problem come from reading the score or converting the data? |
| Performance | Tempo and dynamics, seats and instrument changes, fingering, bow distribution, model versions, tuning tables and random seed. | Can you render under the same conditions and compare just the setting you changed? |
| Listening tests | Each player’s direct signal, section tracks, ensemble with hall sound, timestamps and measurement settings. | At what stage does the problem first become audible? |
| Film | Clean master, shot list, onset and observed gesture times, sources for annotations and chapter boundaries. | Which gestures still need checking? Where should editing resume after a tempo change? |
| Release | Version identifiers, credits, test results and publication links. | Is the audience watching the version you tested? |

Finally, render a short test outside the original production directory. We rebuilt the saved instruments in a separate environment on the same computer and rendered an ensemble test and a stopped violin note. Both WAV files matched the saved versions byte for byte. A different CPU or compiler can change rounding, so in that situation we compare onsets, pitch, harmonics and decay.

---

[Production and text by sidodtv](https://github.com/sidodtv/public-music-score) · [Text licensed under CC BY 4.0](../../../LICENSE) · [Back to the work](README.md)

The license for this text excludes the linked recordings and videos. The physical modeling software and full set of performance parameters are stored separately from this repository.
