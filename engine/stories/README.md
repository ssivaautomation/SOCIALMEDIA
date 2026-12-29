# Serial stories (current format)
Each full movie is 8 to 10 minutes at most, told in parts of about 1 minute, 9:16, 1080x1920, 30 fps. Every part ends with a question and a "PART N COMING SOON" card.
Copy the newest part's folder to a working folder, run engine/setup.sh there, then:
1. `voice.py`: script lines. Narrator (N), Anna on the phone (P), Anna at the door (D), both (B). Keep these voice blends the same in every part.
2. `tl.py`: timing and captions. 3. `r.py still 1 5 9`: preview to sheet.jpg. Always look first.
4. `a.py`: score, effects, voice treatment and subs.srt. It prints how far each line is above the background: keep 9 dB or more.
5. `r.py seg A B p1.mp4` in three background chunks, concat, cover over the first 3 frames, then audio with `volume=+4dB,alimiter=limit=0.84:attack=4:release=80:level=false` (about -14 LUFS), x264 5800k. Keep under 50 MB.
6. `cov.py`: three covers. Style: one scary image with a person in it and 2 to 4 huge words.
What works: darkness, one warm light, the peephole view, the red coat, the 3:03 clock, blue for the phone and red for the door. Keep Anna's hair, coat and hallway identical. Bring new shots and a new scare to every part.
