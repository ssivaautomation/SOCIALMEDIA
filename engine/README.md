# How an episode is made
Read QUALITY.md first. Episode 002 is the technical base from now on.
Copy an episode folder to a working folder outside the repo, run `setup.sh` there, then:
1. `python3 voice.py`: narration (Kokoro, voice bm_george, speed 1.08). Edit the script lines here.
2. `python3 tl.py`: scene and subtitle timing.
3. `python3 r.py still 0 2.2 7.5`: preview frames to `sheet.jpg`. Always look before rendering.
4. `python3 a.py`: music, effects and `.srt`.
5. `python3 r.py seg START END part.mp4`: render frames (30 fps, 1080x1920), in two halves in parallel, then join with ffmpeg concat.
6. Add `mix.wav` with `loudnorm=I=-14:TP=-1.5`, then compress: `hqdn3d=3:3:4:4`, x264 crf 22, maxrate 9M. Keep under 50 MB.
Each episode needs its own scenes, opening and story: do not reuse one template.
