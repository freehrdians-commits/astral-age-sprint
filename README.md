# Astral Age Sprint: One Minute of Star Magic

[![make.fun](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/freehrdians-commits/astral-age-sprint/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/freehrdians-commits/astral-age-sprint/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

A 60-second vertical pilot for an 80s New Age space magic fantasy series,
made entirely by this entry's own program: original characters, original
visuals, original sound — no real people, no borrowed clips, art, music,
logos or characters from other properties.

**The story:** a hooded traveller in a deep violet cloak (glowing cyan
sigil, amber eyes, small chrome orb) crosses a chrome world under pink
and purple nebulae — pyramid peak, chrome bridge, orbiting sigils, a
portal ring, a crystal cathedral, a newborn star, a mirror monolith —
and looks back at the viewer in the final shot, the same traveller the
first shot introduced.

## Files

- `video.mp4` — the entry: 60 s, 1080×1920 vertical, H.264 + AAC.
- `keyframes.jpg` — the 8-still sheet (1004×886, 4×2) the judge sees,
  made from `video.mp4` with the exact ffmpeg commands in the bounty rules.
- `main.py` — the make.fun entrypoint (Python 3.13, standard library
  only): copies `keyframes.jpg` to `/output/entry.png` and prints its path.
- `build_video.py` — the program that made the video: assembles the
  eight stills into a slow-zoom slideshow and synthesizes an original
  synth-pad soundtrack (Am–F–C–G chords from layered sine waves) with ffmpeg.
- `assets/stills/scene1.webp` … `scene8.webp` — the eight original
  stills, one per shot, in story order.

## Rebuild the video

```sh
python3 build_video.py        # writes video.mp4 (requires ffmpeg)
```

Then remake the sheet exactly as the rules prescribe:

```sh
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 video.mp4)
for i in 0 1 2 3 4 5 6 7; do
  T=$(awk -v i=$i -v d="$D" 'BEGIN { printf "%.3f", (i + 0.5) * d / 8 }')
  ffmpeg -v error -y -ss "$T" -i video.mp4 -frames:v 1 \
    -vf "scale=248:441:force_original_aspect_ratio=decrease,pad=248:441:(ow-iw)/2:(oh-ih)/2:black" still-$i.png
done
ffmpeg -v error -y -i still-%d.png -vf "tile=4x2:padding=4:color=black" -frames:v 1 -q:v 3 keyframes.jpg
```

## Entry

- Competition: [Astral Age Sprint: One Minute of Star Magic](https://make.fun/c/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
- Prize: $2, 10 paid places. Entries close 11 December 2026 09:00 WIB.
