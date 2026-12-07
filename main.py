"""Astral Age Sprint: One Minute of Star Magic — entrypoint.

make.fun runs this program (Python 3.13, standard library only, no
network, 60 s) and takes /output/entry.png as the entry's image. The
video itself (video.mp4, 60 s vertical) and its 8-still sheet
(keyframes.jpg, 1004x886, made from video.mp4 with the exact ffmpeg
commands in the competition rules) were made beforehand by
build_video.py in this repo; this program simply hands the sheet in,
exactly as the competition's rules describe.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, "entry.png")
    shutil.copyfile(os.path.join(HERE, "keyframes.jpg"), out)
    print(out)


if __name__ == "__main__":
    main()
