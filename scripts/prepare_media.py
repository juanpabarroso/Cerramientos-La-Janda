from pathlib import Path
from PIL import Image, ImageOps
import json
root=Path("assets")
report=[]
for p in sorted(root.glob("*")):
    if p.suffix.lower() not in (".webp",".png"): continue
    if p.stat().st_size < 100000: continue
    with Image.open(p) as im:
        im=ImageOps.exif_transpose(im)
        sizes=[320,640] if p.name=="317f5ef7670d6d4e.png" else [640,960,1280,1600]
        for width in sizes:
            if width>im.width: continue
            copy=im.copy()
            copy.thumbnail((width,10000),Image.Resampling.LANCZOS)
            dest=p.with_name(f"{p.stem}-{width}w.webp")
            copy.save(dest,"WEBP",quality=88 if p.suffix==".png" else 85,method=6)
            report.append({"original":str(p),"variant":str(dest),"width":copy.width,"height":copy.height,"bytes":dest.stat().st_size,"original_bytes":p.stat().st_size})
Path("media-report.json").write_text(json.dumps(report,indent=2))
print(json.dumps(report,indent=2))
