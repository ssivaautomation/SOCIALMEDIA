# W01 hole through the Earth (version 2, 31 s, TikTok only). Copy this folder for the next video.
Work in /home/claude/wNN: copy these files, run `engine/setup.sh` and `engine/kit/setup.sh` (about 4 min), then
`gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC w.c -o w.so -lm`; `python3 voice.py; python3 tl.py`;
`mkdir img; OUT=$PWD/img python3 shots.py` (4 transparent stills, 5 min; add `q` for a 30 s test); `python3 r.py still 1 2 3` (sheet);
`python3 a.py`; `python3 cov.py`; `bash build.sh out.mp4` (6 min, run in background).
- shots.py: man in his 40s, beard, teal coat, arms out, pasted on any scene with man(). Change age, gender, hair and coat for the next person. nod below 0 = face up.
- w.c tun(): tunnel, ground with a hole, sky exit. r.py earth(): cut-open planet. a.py: hit() and drive() = exciting orchestra.
- Next video: different opening and story shape (this one: fall, 4 timed stages, falls back forever, call a friend).
Facts: 38 min fall and about 8 km/s at the centre: arxiv.org/abs/1308.1342 (Klotz, Am. J. Phys. 2015). Zero gravity at the centre, heat: West Texas A&M (wtamu.edu/~cbaird). With air you would never get through, so the script says "no air".

## Why version 1 was rejected by Ssiva (30 Dec 2026): "no hook, no powerful music, viewers can't understand what the video is about"
- Hook: say and show the full question in the first 2 seconds, over the action itself, with the question in huge words.
- Clear: show the whole idea as one simple picture (cut-open Earth) before the stages, and keep a small "you are here" map on screen.
- Music: a.py is now trailer music (kick, bass, braams, orchestra). Only the speech band (260-5500 Hz) dips under the voice, so the drums stay loud; keep the voice 9 dB above the music in that band.
