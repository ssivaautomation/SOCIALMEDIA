# Serial stories (current format)
Parts of about 35 seconds from part 4 on (the owner chose this on 30 December 2026; parts 1 to 3 were about 53), 9:16, 1080x1920, 30 fps, whole story at most 8 to 10 minutes. Newest base: `303am/part-5`.
## Make a part (reuse the kit, do not build new tools)
1. In a working folder /home/claude/pN: copy the newest part's folder. Run `engine/setup.sh` there (Earth images core.py loads), then `engine/kit/setup.sh`; voices come from kit/tts (vox.py).
2. `voice.py`: edit the lines only, keep the voices. Then `tl.py`.
3. `OUT=$PWD/img python3 /home/claude/kit/shots.py far,scare,...`: realistic Anna stills. Start this in the background first: 2 to 4 minutes each. Set peep/close/happy arguments (distance, tilt, expression, lamp) for new shots; stills are animated in r.py with hole() and face().
4. `r.py`: change the shots. `python3 r.py still ...` for ONE preview sheet. 5. `a.py`: the score uses P/M/X from orch.py; it prints how far each line sits above the bed: keep 9 dB.
6. `cov.py`, then `build.sh OUT.mp4` does everything else and writes chk.jpg.
## Standard
- Hook: the scariest line is spoken in the first 1.5 seconds, over a real face, in huge words, with an orchestra hit on frame one, then knocks. No greeting, no slow opening.
- Cover: always the realistic Anna (or another realistic person), face close, one eye visible, 2 to 4 huge words.
- It is a FILM with characters: Daniel (husband, has his own voice and lines) and Anna. The narrator speaks about them in the third person and never says "you" or "your"; on-screen words say HIS, not YOUR.
- Voices: the cast in part-2/voice.py (chosen by the owner). Narrator slow and heavy, with pauses. Music: real recorded orchestra, tender piano for love, near silence before a scare.
- The red coat, dark hair, hallway, 3:03 clock, blue for the phone and red for the door stay the same.
- From part 2 on, new stills are in the part's own `shots.py` (it imports the kit): run it from the working folder. Close faces take 7 to 12 minutes each, peephole shots 2 to 3.
- Part 3 adds to r.py: feed() + ui() + box() (door camera view with a detection box) and card() (face recognised card). In its shots.py, lit() is the close face with any lights. Run kit/setup.sh from the repo, not from /home/claude/kit.
- Story fact from part 3: the door camera recognised Anna and said her last visit was 1 YEAR AGO; Anna on the phone said "Don't ask me that".
- Part 4 adds to shots.py: yard() (foggy graveyard, mourners, headstone) and place(); to r.py: prn() + pic() (paper photo held in the dark), onfloor() (photo sliding on the hall floor), crop() and split() (two Annas side by side). grade.py makes the raw cover render cold and half in shadow: copy the raw render to s/cover_raw.png first. Keep Anna's nod near 0 in close faces, or her hair hides both eyes.
- Story fact from part 4: a photo of a funeral, "one year ago", ANNA on the stone. The second time it is shown, she stands behind Daniel in it. The Anna at the door said "You cried all night, my love" and "Turn around!". Anna on the phone said "I'm still here."
- Part 5 adds to shots.py: peek() (Anna leaning out from behind a door, one eye), slot() (letter slot in the front door: shut, then eyes), room() (bedroom door at the end of the hall: dark, lit, with her in it). Test every new still first with `Q=.25 OUT=$PWD/t` (15 seconds each); full size takes 3 to 9 minutes, so run it in the background. To r.py: view() (any still, any point, any zoom), bubble() (text message), stack() + stackui() (two choices, one above the other).
- Hair: when her head tilts to the right (a above .1), use part=.018 and cover=-.42, or the top of her head shows bare. For eyes through a slot, use part=0, cover=-1.1 and 11,000 hairs, or the hair hides one eye.
- Story fact from part 5: Anna on the phone said "I'm in the bedroom" and "I never left you, my love". The bedroom light turned on and she stands in there in the red coat, barefoot. Her voice came from the phone and the bedroom together. The knocking stopped; the Anna at the front door asked "Daniel... who is in there?", then looked through the letter slot: "I can see you!".
