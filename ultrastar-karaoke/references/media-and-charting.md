# Media and charting

## Match the soundtrack

Run the comparison on the original video with sound, before creating the muted video for the song folder:

```sh
uv run --with numpy --with scipy python scripts/audio-sync.py \
  'studio-audio.mp3' 'official-video.mp4'
```

It correlates six excerpts over the usable common duration. If the video opens with a skit or has a long title sequence, retry with a suitable `--max-offset` in seconds before calling it a different take. A positive offset means the point occurs later in the video soundtrack. Encore seeks to `song time + VIDEOGAP`, so a measured positive offset stays positive in the Encore chart. Check other players' sign conventions separately. Weak or inconsistent results require more investigation; repeated rhythms can create false matches, so compare different sections.

For matched media, retain the original music file and strip the redundant soundtrack from a compatible MP4:

```sh
ffmpeg -v error -n -i 'official-video.mp4' -map 0:v:0 -c copy \
  -movflags +faststart 'video.mp4'
```

Prefer H.264 in MP4 for a portable local package. Set `#VIDEO:video.mp4` and `#VIDEOGAP:` in seconds. If the selected video has a different performance and the video is required, propose a chart against that recording or find a matching source. A studio chart should not silently switch to a live take.

## Generate a draft when there is no chart

- Extract a vocal stem using Demucs or another available separator. With Demucs, `--two-stems=vocals -d cpu --shifts 0` is a reasonable local starting point. Use a task-local environment for dependencies.
- Align the known lyrics to the vocal stem with WhisperX or a CTC forced aligner. For English, the torchaudio `WAV2VEC2_ASR_BASE_960H` pipeline can align a normalized transcript. Keep the original display text separate. Long instrumental sections and repeated lyrics can fool a full-track forced alignment; constrain the affected lines to vocal regions or mark their times from the recording.
- Estimate pitch on voiced frames of the isolated stem (for example pYIN), convert to `MIDI − 60`, and choose stable pitches within each syllable. Watch for bleed or octave errors, especially in mixed clean and harsh vocals. Split sustained melodic changes with `~` continuation notes when the pitch really changes. Use `F` for deliberately unscored vocals.
- Use an absolute grid such as `#BPM:375` (40 ms per tick) and `#GAP` in milliseconds to put the first scored phrase at tick zero. Each `: start length pitch text` row is a note. Include a space between words in the text field; continuation syllables omit the extra space. Use `- beat` between phrases and end with `E`. Compare reconstructed text to the source before import.
- Check the evidence by section, not just average confidence. For example, a small number of bad alignments can move a whole repeated verse into an instrumental break. If listened sync or scoring could not be checked, say so explicitly.

## Set golden notes, preview, and medley

- Turn a few clearly pitched regular notes (`:`) on recognizable hooks into golden notes (`*`). Prefer notes with reliable pitch and clean boundaries; changing a marker should leave the beat, length, pitch and lyric intact. Give each recurring hook a chance to earn bonus points rather than concentrating them in one long hold. Use `R`/`G` only for actual spoken rhythmic vocals and duet parts only for distinct singable lines.
- Choose a representative excerpt with clean phrase boundaries, often around 30 seconds. Set `#MEDLEYSTARTBEAT` and `#MEDLEYENDBEAT` to chart beats at the first note start and last note end. Set `#PREVIEWSTART` in seconds from the start of the audio, including `#GAP`: `gap_ms / 1000 + start_beat * 15 / chart_bpm`. Encore uses the medley start as the preview cue when both tags exist. A stored medley range does not imply the player offers a medley mode.
- For USDB, retain the exact recording and timing information. See the [UltraStar format](https://usdx.eu/format) and [USDB Syncer authoring guide](https://github.com/bohning/usdb_syncer/wiki/11-steps-to-create-the-perfect-song!) for preserving preview and medley cues as source metadata.
