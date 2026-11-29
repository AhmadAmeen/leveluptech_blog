# Cloudflare Pages build step: decode text-encoded images into /assets.
import base64, pathlib
src = pathlib.Path("assets-b64"); out = pathlib.Path("assets"); out.mkdir(exist_ok=True)
for p in src.glob("*.b64"):
    (out / p.stem).write_bytes(base64.b64decode(p.read_text()))
    print("decoded", p.stem)
