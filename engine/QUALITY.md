# Quality standard (episode 002 is the benchmark; never go below it)
Aim: a cinematic science documentary. One excellent video beats ten ordinary ones.

- **First 3 seconds:** extraordinary moving visual, spoken hook, impact sound, large text. No greeting, logo or slow title.
- **Visuals:** cinematic rendered scenes (`s.c`: sun, landscape and sea, planets, globe, seafloor) with camera movement, bloom, grain and colour grade. Write NEW scenes for each topic; reuse the noise, sky, globe and post tools, not the shots. A new shot every 2 to 5 seconds. No flat cartoon scenes.
- **Narrator:** deep blend (68% am_onyx, 32% bm_george), speed 0.80 to 1.04 set line by line, real pauses, warm EQ, compression, light reverb.
- **Music:** original score in `a.py` played with FluidSynth. It must change with the story: impact, tension, a real silence, build, orchestral climax, quiet ending.
- **Effects:** timed to cuts and key words.
- **Mix:** narration at least 7 dB above the music and effects in every line; about -14 LUFS; peak below -1 dB. Use gain plus a limiter, not loudnorm, so quiet moments stay quiet. Keep narration, music and effects as separate stems.
- **Captions:** word by word, key words coloured, inside the safe area (about y 200 to 1450 on 1080x1920).
- **Thumbnails:** three 1080x1920 options (`th.py`), 2 to 5 words, readable at 135 px wide, true to the video. Also keep one strong cover frame in the first 2 seconds, because the apps let you pick a frame.
- **Ending:** a line that echoes the hook so the video loops.

Score out of 100 before asking for approval: thumbnail 15, hook 20, narration 15, music and sound 15, visuals 15, story 10, captions 5, technical 5. Below 85, fix the weakest part first. This is an estimate, not a prediction of views. Claude cannot hear audio, so say so.
Must pass regardless of score: science checked against sources, licences recorded, safe content.
