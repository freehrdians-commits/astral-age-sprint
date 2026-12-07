#!/usr/bin/env python3
"""Build video.mp4 for 'Astral Age Sprint: One Minute of Star Magic'.

Assembles a 60-second vertical (1080x1920) slideshow MP4 from the eight
original AI-generated stills in assets/stills/ (scene1..scene8.webp):
each still plays for 7.5 s with a slow Ken Burns zoom, in story order, so
the hooded traveller who opens the video is the same traveller who closes
it. The soundtrack is an original synth-pad drone synthesized with ffmpeg
from layered sine waves (four chords: Am - F - C - G); no borrowed music,
clips, art or logos anywhere in the video.

Usage: python3 build_video.py   (writes video.mp4 next to this script)
Requires: ffmpeg / ffprobe on PATH.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STILLS = [os.path.join(HERE, "assets", "stills", "scene%d.webp" % i)
          for i in range(1, 9)]
OUT = os.path.join(HERE, "video.mp4")
SCENE_LEN = 7.5          # seconds per still
FPS = 30
FRAMES = int(SCENE_LEN * FPS)   # 225 frames per scene
WIDTH, HEIGHT = 1080, 1920

# Original synth-pad chords (Hz), one chord per 15 s, two scenes each.
CHORDS = [
    [110.00, 164.81, 220.00, 261.63, 329.63],   # Am
    [87.31, 174.61, 220.00, 261.63, 349.23],    # F
    [130.81, 196.00, 261.63, 329.63, 392.00],   # C
    [98.00, 146.83, 196.00, 246.94, 293.66],    # G
]
DRONE_HZ = 55.00
SHIMMER_HZ = 1318.51


def build_video_filter():
    """zoompan chain for every still, then concat into one video stream."""
    parts = []
    for i in range(8):
        # Alternate zoom direction so the slideshow breathes: even scenes
        # zoom in, odd scenes zoom out.
        if i % 2 == 0:
            zoom = "1+0.0004*on"
        else:
            zoom = "1.09-0.0004*on"
        parts.append(
            "[{i}:v]scale=1296:2304,"
            "zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            ":d={d}:s={w}x{h}:fps={fps},setsar=1[v{i}]".format(
                i=i, z=zoom, d=FRAMES, w=WIDTH, h=HEIGHT, fps=FPS))
    parts.append("".join("[v%d]" % i for i in range(8))
                 + "concat=n=8:v=1:a=0,format=yuv420p[vout]")
    return ";".join(parts)


def build_audio_filter():
    """Layered sine pad: 4 chords x 5 notes + low drone + high shimmer.

    Audio inputs are files 8..29 (the 8 stills are files 0..7), so every
    audio label addresses input 8 + n.
    """
    srcs = []
    labels = []
    n = 0
    for ci, chord in enumerate(CHORDS):
        for hz in chord:
            srcs.append(
                "sine=frequency={hz}:sample_rate=44100:duration=60".format(hz=hz))
            labels.append(
                "[{idx}:a]volume=0.10,afade=t=in:st={st}:d=4,"
                "afade=t=out:st={st2}:d=4[a{n}]".format(
                    idx=8 + n, n=n, st=ci * 15, st2=ci * 15 + 11))
            n += 1
    srcs.append("sine=frequency={hz}:sample_rate=44100:duration=60".format(
        hz=DRONE_HZ))
    labels.append("[{idx}:a]volume=0.08,afade=t=in:st=0:d=3,"
                  "afade=t=out:st=55:d=5[a{n}]".format(idx=8 + n, n=n))
    n += 1
    srcs.append("sine=frequency={hz}:sample_rate=44100:duration=60".format(
        hz=SHIMMER_HZ))
    labels.append("[{idx}:a]volume=0.015,tremolo=f=0.1:d=0.6,"
                  "afade=t=in:st=0:d=5,afade=t=out:st=54:d=6[a{n}]".format(
                      idx=8 + n, n=n))
    n += 1
    mix = "".join("[a%d]" % i for i in range(n))
    labels.append(mix + "amix=inputs={n}:normalize=0,"
                  "lowpass=f=1400,volume=0.9,"
                  "afade=t=in:st=0:d=2,afade=t=out:st=55:d=5[aout]".format(n=n))
    return srcs, ";".join(labels)


def main():
    for path in STILLS:
        if not os.path.exists(path):
            sys.exit("missing still: %s" % path)
    audio_srcs, audio_filter = build_audio_filter()
    cmd = ["ffmpeg", "-v", "error", "-y", "-progress", "encode-progress.log"]
    for path in STILLS:
        # Single frame per input: zoompan's d=225 turns that one frame
        # into the scene's 225 frames. (Do NOT -loop the still: zoompan
        # would duplicate every looped frame 225x and the first scene
        # would fill the whole video.)
        cmd += ["-i", path]
    for src in audio_srcs:
        cmd += ["-f", "lavfi", "-i", src]
    cmd += ["-filter_complex",
            build_video_filter() + ";" + audio_filter,
            "-map", "[vout]", "-map", "[aout]",
            "-t", "60",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
            "-r", str(FPS), "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "128k",
            "-movflags", "+faststart", OUT]
    print("building video.mp4 (60 s, 1080x1920, 8 scenes x 7.5 s) ...")
    subprocess.run(cmd, check=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
