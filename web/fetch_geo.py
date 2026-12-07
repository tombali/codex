"""Coast, rivers and modern borders from Natural Earth (public domain) -> web/geo.json.

Downloads are cached in sources/natural_earth/. Stdlib only.
"""
import json
import urllib.request
from pathlib import Path

WEB = Path(__file__).resolve().parent
CACHE = WEB.parent / "sources" / "natural_earth"
BASE = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
WORLD = (-1.5, 39.0, 24.5, 49.5)  # W, S, E, N - keep in step with fetch_terrain.py and js/map.js
LAYERS = {
    "coast": ("ne_10m_coastline.geojson",),
    "rivers": ("ne_10m_rivers_lake_centerlines.geojson", "ne_10m_rivers_europe.geojson"),
    "borders": ("ne_10m_admin_0_boundary_lines_land.geojson",),
}


def fetch(name):
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if not path.exists():
        request = urllib.request.Request(BASE + name, headers={"User-Agent": "map-build/1.0"})
        with urllib.request.urlopen(request, timeout=300) as response:
            path.write_bytes(response.read())
    print(f"  {name}: {path.stat().st_size / 1e6:.1f} MB")
    return json.loads(path.read_text(encoding="utf-8"))


def simplify(points, eps):
    """Douglas-Peucker, without recursion."""
    if len(points) < 3:
        return points
    keep = {0, len(points) - 1}
    stack = [(0, len(points) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = points[a], points[b]
        dx, dy = x2 - x1, y2 - y1
        best, index = 0.0, None
        for i in range(a + 1, b):
            x, y = points[i]
            t = max(0, min(1, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy or 1)))
            distance = ((x - x1 - t * dx) ** 2 + (y - y1 - t * dy) ** 2) ** .5
            if distance > best:
                best, index = distance, i
        if best > eps:
            keep.add(index)
            stack += [(a, index), (index, b)]
    return [points[i] for i in sorted(keep)]


def clip(line):
    """Runs of the line inside WORLD, with one point beyond each end."""
    w, s, e, n = WORLD
    run, out = [], []
    for i, (x, y) in enumerate(line):
        if w <= x <= e and s <= y <= n:
            if not run and i:
                run.append(line[i - 1])
            run.append((x, y))
        elif run:
            run.append((x, y))
            out.append(run)
            run = []
    if run:
        out.append(run)
    return out


def main():
    geo = {}
    for layer, files in LAYERS.items():
        geo[layer] = []
        for name in files:
            for feature in fetch(name)["features"]:
                shape = feature["geometry"]
                if not shape:
                    continue
                lines = shape["coordinates"] if shape["type"] == "MultiLineString" else [shape["coordinates"]]
                for line in lines:
                    for part in clip([(p[0], p[1]) for p in line]):
                        part = simplify(part, 0.008)
                        if len(part) > 1:
                            geo[layer].append([[round(x, 3), round(y, 3)] for x, y in part])
    out = WEB / "geo.json"
    out.write_text(json.dumps(geo, separators=(",", ":")), encoding="utf-8")
    print({k: len(v) for k, v in geo.items()}, f"-> {out.name} {out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
