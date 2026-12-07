"""Build the lab.

    python3 dev/build.py                     # writes index.html (a complete page you can open directly)
    python3 dev/build.py --artifact out.html # also writes the body-only version used for the claude.ai artifact

dev/lab.src.html is the source. It holds the placeholder __DISK_TEX__, replaced here by the
Blender plasma texture (dev/disk_plasma_2048x1024.webp, the same one the Black Hole Lensing Lab uses).
"""
import base64, pathlib, sys

here = pathlib.Path(__file__).resolve().parent
root = here.parent
src = (here / "lab.src.html").read_text()
tex = base64.b64encode((here / "disk_plasma_2048x1024.webp").read_bytes()).decode()
body = src.replace("__DISK_TEX__", tex)

head, rest = body.split("<style>", 1)
style, after = rest.split("</style>", 1)
page = ("<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n"
        "<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n"
        + head + "<style>" + style + "</style>\n</head>\n<body>\n" + after + "\n</body>\n</html>\n")
(root / "index.html").write_text(page)
print("index.html", len(page), "bytes")

if "--artifact" in sys.argv:
    out = pathlib.Path(sys.argv[sys.argv.index("--artifact") + 1])
    out.write_text(body)
    print(out, len(body), "bytes")
