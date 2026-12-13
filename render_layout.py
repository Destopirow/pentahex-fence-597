"""Regenerate the SVG witness from layout597.json (Python standard library)."""
import colorsys
import json
import math
from pathlib import Path

here = Path(__file__).resolve().parent
pieces = [list(map(tuple, row)) for row in json.loads((here / "layout597.json").read_text())]
wall = {q for p in pieces for q in p}
steps = [(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)]
lo = tuple(min(z[i] for z in wall)-1 for i in (0,1))
hi = tuple(max(z[i] for z in wall)+1 for i in (0,1))
box = {(x,y) for x in range(lo[0],hi[0]+1) for y in range(lo[1],hi[1]+1)}
outside = {lo}
todo = [lo]
for x,y in todo:
    for i,j in steps:
        b=x+i,y+j
        if b in box and b not in wall and b not in outside:
            outside.add(b)
            todo.append(b)
hole = box - wall - outside
assert len(hole) == 597

def xy(c):
    q,r=c
    return q+r/2,-r*math.sqrt(3)/2

def polygon(c):
    x,y=xy(c)
    return [(x+math.cos(math.radians(30+60*k))/math.sqrt(3),
             y+math.sin(math.radians(30+60*k))/math.sqrt(3)) for k in range(6)]

def svg_path(c):
    return "M"+"L".join(f"{a:.5f},{b:.5f}" for a,b in polygon(c))+"Z"

def hue(i):
    return "#"+"".join(f"{round(255*x):02x}" for x in colorsys.hsv_to_rgb((0.13+i*0.618033989)%1,0.53,0.78))

points = [p for c in wall for p in polygon(c)]
x0,x1=min(a for a,b in points)-1,max(a for a,b in points)+1
y0,y1=min(b for a,b in points)-1,max(b for a,b in points)+1
out=[f'<svg xmlns="http://www.w3.org/2000/svg" role="img" aria-labelledby="title desc" viewBox="{x0:.4f} {y0:.4f} {x1-x0:.4f} {y1-y0:.4f}">',
     '<title id="title">Pentahex fence with 597 free cells</title>',
     '<desc id="desc">Twenty-two colored pentahexes surround one pale connected region of 597 unit hexagons.</desc>',
     f'<rect x="{x0:.4f}" y="{y0:.4f}" width="{x1-x0:.4f}" height="{y1-y0:.4f}" fill="#ffffff"/>',
     '<path fill="#eaf2f4" stroke="#d7e5e9" stroke-width="0.027" d="'+"".join(svg_path(c) for c in sorted(hole))+'"/>']
for i,p in enumerate(pieces):
    out.append('<path stroke="#253645" stroke-width="0.036" stroke-linejoin="round" fill="'+hue(i)+'" d="'+"".join(svg_path(c) for c in p)+'"/>')
center = [xy(c) for c in hole]
cx=sum(p[0] for p in center)/len(center)
cy=sum(p[1] for p in center)/len(center)
out.append(f'<text x="{cx:.4f}" y="{cy-.15:.4f}" fill="#203948" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size="2.1" font-weight="bold">597</text>')
out.append(f'<text x="{cx:.4f}" y="{cy+1.15:.4f}" fill="#34566b" text-anchor="middle" font-family="DejaVu Sans, sans-serif" font-size=".78">enclosed hexagons</text>')
out.append('</svg>')
(here / "figures" / "layout597.svg").write_text("\n".join(out)+"\n")
