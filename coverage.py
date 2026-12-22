"""Where high-resolution imagery exists."""

from datetime import date
from math import isfinite


def box(coords):
    x,y,X,Y = coords
    if not all(map(isfinite,coords)) or x>=X or y>=Y:
        raise ValueError("Malformed bounding box")
    return x,y,X,Y


def analyze(data):
    x,y,X,Y = box(data["bounds"])
    xs,ys = {x,X},{y,Y}
    kept = []
    for sensor,stamp,gsd,cloud,extent in data["scenes"]:
        date.fromisoformat(stamp)
        a,b,A,B = box(extent)
        if not 0<=cloud<=100 or not isfinite(gsd) or gsd<=0:
            raise ValueError("Invalid scene metadata")
        if cloud > data["max_cloud_pct"] or gsd > data["max_gsd_m"]:
            continue
        a,b,A,B = max(a,x),max(b,y),min(A,X),min(B,Y)
        if a<A and b<B:
            xs.update([a,A])
            ys.update([b,B])
            kept.append((sensor,stamp,a,b,A,B))
    xs,ys = sorted(xs),sorted(ys)
    covered = overlap = 0
    gaps = []
    for i,j in zip(xs,xs[1:]):
        for k,l in zip(ys,ys[1:]):
            hits = sum(a<=i<A and b<=k<B for _,_,a,b,A,B in kept)
            covered += (hits>0)*(j-i)*(l-k)
            overlap += (hits>1)*(j-i)*(l-k)
            if not hits:
                gaps.append([i,k,j,l])
    return dict(qualified=[list(r[:2]) for r in kept], unique_m2=covered, overlap_m2=overlap,
                coverage_pct=100*covered/((X-x)*(Y-y)), gap_boxes=gaps)

def main():
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, nargs="?", default=Path(__file__).with_name("example.json"))
    parser.add_argument("-o", "--output", type=Path)
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        report = analyze(payload)
        output = json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.write_text(output + "\n", encoding="utf-8")
        else:
            print(output)
    except (ValueError, KeyError, TypeError, OSError, IndexError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
