# Pictures at an Exhibition · Source and transcription

[English](TRANSCRIPTION.md) · [日本語](TRANSCRIPTION.ja.md) · [简体中文](TRANSCRIPTION.zh-CN.md)

[← Score and downloads](README.md) · [Find a bar](review/SourceMap.csv) · [Review log](review/Review-2386.csv)

## Which score did we read?

We used the **full orchestral score of Maurice Ravel’s orchestration** of Modest Mussorgsky’s *Pictures at an Exhibition*. In the [IMSLP catalog](https://imslp.org/wiki/Pictures_at_an_Exhibition_%28Mussorgsky%2C_Modest%29#IMSLP78809), find **For Orchestra (Ravel)** and choose [Complete Score #78809](https://imslp.org/wiki/Special:ImagefromIndex/78809) (129 pages). The same section also lists a manuscript and other printings with different pagination.

| What to check | Identification |
|---|---|
| Publication of the orchestral edition | Éditions Russes de Musique, Paris, 1929, according to IMSLP |
| Copy transcribed | Boosey & Hawkes, New York, plate **B. & H. 17841**. The reprint is undated. IMSLP places it after 1947. |
| What the scan shows | The footer of printed page 1 names Edition Russe de Musique in the 1929 copyright notice and Boosey & Hawkes in the printing credit. The plate number appears at the lower right. |
| Pagination | PDF page 1 lists the instruments. Printed pages 1–128 occupy PDF pages 2–129. |
| Local copy used for transcription | 11,955,026 bytes. SHA-256 is shown below and in [score.json](score.json). |

```text
775b52ab30a1776aa5c381545aeead4b38e194658dd170bb2b9a1954111f3b60
```

The year in the folder name refers to the publication of the orchestral edition. The fingerprint identifies the specific file we read. IMSLP hosts the scan. The [repository license](../../../LICENSE) covers the contributions made here.

## Find a passage in the scan

[SourceMap.csv](review/SourceMap.csv) has one row for each bar in performance order. Start with `full_bar` from the complete MusicXML, or use `section` and `section_bar` from a separate movement. Read `printed_page` on paper or enter `pdf_page` in the viewer. `events_first_line` and `events_last_line` give the inclusive line range in [Events.csv](data/Events.csv), counting its header as line 1. `review_ids` lists the corresponding case numbers, separated by spaces.

**Example from the opening Promenade.** Look up section 01, bar 10. The double bass is on the bottom staff of printed page 2 (PDF page 3). Filter lines 337–454 of [Events.csv](data/Events.csv) for instrument `k` to find its eight pizzicato attacks. The third is printed as D-flat. The CSV displays C♯2 for the same sounding pitch, MIDI 37. In this CSV, the fourth column, headed `通し小節`, counts bars within a section. Match it to `section_bar` together with the section number in column 1.

Two numbering details matter. Section 09 plays the 22 bars on printed pages 44–45 twice, so section bars 1 and 23 both lead to printed page 44. Section 10 counts the short pickup as bar 1. Rehearsal marks are a separate numbering system.

## How the transcription was made

1. **Locate the staves.** We rendered the scan in grayscale at four times the PDF coordinates (2,753 × 3,898 pixels). A Python and OpenCV routine sampled strips across the page, followed each five-line staff as it sloped and used vertical strokes shared by adjacent staves to locate barlines. A page index supplied the instrument order, clefs, key signature and corrections to ambiguous barlines. This matters when silent staves drop out.
2. **Enter the musical reading.** With AI assistance, we inspected enlarged passages and encoded the parts in Python. For the first Promenade we reused a separately entered reference table tied to the same PDF hash. The other 14 sections used section-specific instructions for notes, chords, rests, repetitions and changes of voice. The full score supplied the parts and their rhythms. Simultaneous players sharing a staff were assigned to separate voices as needed.
3. **Convert to sounding pitch.** We read the clef, key signature, local accidentals, octave markings and the instrument’s current transposition. For example, a horn in F sounds seven semitones below its written pitch. A change between B-flat and A clarinets changes the conversion by one semitone. We stored onset and duration in eighth-note units from the start of each section.
4. **Save and reopen.** We saved one JSON file per section and kept snapshots by SHA-256. The comparison used the files read back from disk. We checked bar boundaries, ties and overlapping notes assigned to one wind or brass player. For the opening 24 bars we also compared 384 instrument–bar pairs with the reference table, including rests. That table also fed the first section, so this is a consistency check.
5. **Compare against the image.** A separate optical music recognition (OMR) pass estimated pitch candidates. We examined the associated staff crops and surrounding bars, corrected the input where warranted, then repeated the export and comparison. The [review log](review/Review-2386.csv) records decisions and the changed events.

### What the optical check can tell us

We trained a small convolutional network in PyTorch for 2,300 steps on **10,880 synthetic staff images** of 128 × 136 pixels. They included chords, stems, beams, ledger lines, accidentals, slurs and variations in print quality. The six output maps locate three notehead shapes and flats, sharps and naturals. Staff position and the page index turn these detections into tentative sounding pitches.

The comparison groups pitches by **section, bar and instrument**. It includes notes sustained across a barline and filters weak image-only detections. A pitch set can match even when two notes are reversed, a repeated note is missing or a duration is wrong. Shared staves and single-line percussion also limit coverage. We used discrepancies to decide where to look again.

We also tested [Audiveris 5.11.0](https://github.com/Audiveris/audiveris/releases/tag/5.11.0) on printed pages 1–4, 118, 119 and 125. At both tested sizes, the exported first part had the expected bar count on three of seven pages. On the first page, the opening trumpet passage contains four eighth notes. Neither trial identified those four correctly in the unedited export. The enlarged trial also used a different OCR dictionary. These trials informed the review only. [Trial data](review/Audiveris.csv) · [Test notes in Japanese](review/Audiveris.md)

## Two decisions you can check

| Case | Where to look | Decision |
|---|---|---|
| **177** · retained | Section 02, bar 75 · full bar 99 · timpani · printed p. 13 / PDF p. 14 | The flat is not repeated. The preceding tuning indication and the parallel ensemble passage support E-flat. This remains an interpretation. |
| **971** · revised | Section 10, bar 26 · full bar 491 · viola · printed p. 57 / PDF p. 58 | Two touching heads in a pizzicato chord occupy the same space above the staff. We read the natural as applying to both and recorded the unison twice. In [10.json](data/10.json), entries 1,691 and 1,692 in `notes` both carry MIDI 69, counting from 1. |

To follow case 971, find `10-26-a` in the last column of [Review-2386.csv](review/Review-2386.csv). Then filter lines 22,516–22,601 of [Events.csv](data/Events.csv) for instrument `a`. Its onset column is relative to the bar. The JSON onset is relative to the section. The final CSV column points to the one-based JSON note number.

## How to read the numbers

- [Review-2386.json](review/Review-2386.json) summarizes the focused review. Of 2,386 original pairs, we changed 421 and kept 1,965. We revised 124 other pairs, including related passages. This gives **545 changed pairs**.
- On rerunning the detector, 102 original differences cleared, 2,284 persisted and 67 new ones appeared. The log includes all 2,453 cases. The [current comparison](review/Optical.csv) contains 2,351 differences across 8,194 tested pairs. A corrected reading may still disagree with the detector.
- [Corrections.csv](review/Corrections.csv) compares the very first draft with this release, a longer interval covering 942 changed pairs. [Verification.csv](review/Verification.csv) gives counts and hashes by section.

## What the exports preserve

The 40,346 JSON rows include 12 tie continuations, leaving **40,334 attacks**. A note crossing a barline can occupy several CSV rows. Rest rows mark gaps shared by all voices of an instrument. A player’s own rests must be inferred from that voice’s events.

MusicXML and MIDI use 1,200 divisions or ticks per quarter note. MusicXML splits sustained notes at barlines and ties the fragments. MIDI joins ties before applying the gate fraction to each duration. Tempo curves, pauses, dynamics, gate lengths, enharmonic spelling and some articulations reflect editorial choices.

We validated all 16 MusicXML files against the [MusicXML 4.0 schema](https://www.w3.org/2021/06/musicxml40/listings/musicxml.xsd/), compared each MXL with its XML, and read back the pitches, timings and MIDI note-on/off events. [Exports.csv](review/Exports.csv) summarizes the results. These checks can detect conversion errors. The source reading still benefits from a musician’s review.
