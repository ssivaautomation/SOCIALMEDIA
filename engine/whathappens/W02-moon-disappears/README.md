# W02 the Moon disappears (32 s, TikTok only). Newest base: copy this folder for the next video.
Work in /home/claude/wNN: copy files, run `engine/setup.sh` and `engine/kit/setup.sh`, then
`mkdir -p dl/g; cd dl; npm pack globe.gl; tar xzf globe.gl-*.tgz -C g`; copy `example/moon-landing-sites/lunar_surface.jpg` to `moonmap.jpg` (NASA Moon map, only for Moon scenes);
compile s.c (gcc line in engine/setup.sh); `python3 voice.py; python3 tl.py`; `OUT=$PWD/img python3 shots.py` (12 min, `q` = quick test, names = only those); `python3 r.py still 1 2 3`; `a.py`; `cov.py`; `bash build.sh out.mp4` (5 min).
- s.c scenes: sea (night, moonlit or day), tide (half under water), ice (glacier over hills), orb (the Earth, any tilt). r.py: moonspr()/moon() real Moon that crumbles, dust, bird, fish, rope, track() = time line.
- shots.py: woman in her 60s, silver hair, mustard coat. Views: moon, dark, back, cam. Check a full-size still early: a quick test hides faults at the ears and collar.
- asr.py reads the finished sound back as text (needs the free whisper-base.en model from the sherpa-onnx releases): proves every word is clear.
- tl.py now breaks captions at every comma and full stop. In r.py never reuse a name in frame() after the scenes: the overlays read it later.
- Story shape: light goes out, rope snaps, time line of 4 stages, twist (it is already leaving), choice of two. Next video: a different opening and shape.
Facts: tides less than half as big, wobble grows slowly: astronomy.com/science/what-if-the-moon-disappeared-tomorrow. Birds that use moonlight, seasons: space.com/what-would-happen-if-the-moon-disappeared. Tilt: 0 to 85 degrees in older work, about 10 to 25 in newer (ntrs.nasa.gov/citations/20140011208), so the script says "could" and gives no number. 1 to 2 degree shifts help cause ice ages: space.com/12574. Moon leaves 3.8 cm a year: space.com.
