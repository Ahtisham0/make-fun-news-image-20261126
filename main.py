"""news-image-20261126: copy the pre-rendered front page to /output/entry.png.

Standard library only; the program runs with no network and writes the same
bytes on every run, because it copies a fixed file. The image itself is a
one-page newspaper front page drawn for Thursday 26 November 2026: six
stories (Cairo tanker fire, Gaza strikes, Houthi attack on Jizan port,
Mumbai 26/11 anniversary, US Thanksgiving and 4.3% GDP growth, Trump trade
deals with Japan and Indonesia) plus a footer strip of further news.
"""
import os
import shutil

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, "entry.png")
dst = os.path.join(out_dir, "entry.png")
shutil.copyfile(src, dst)
print("wrote", dst, os.path.getsize(dst), "bytes")
