"""Hillshade images from the public AWS Terrain Tiles -> web/img/terrain_*.png.

Method and light settings follow populus-early-modern-croatia/web/fetch_terrain.py,
at coarser zooms. Tiles are cached in sources/terrain_tiles/. Needs PyMuPDF.
"""
import math
import time
import urllib.request
from pathlib import Path

import pymupdf

WEB = Path(__file__).resolve().parent
CACHE = WEB.parent / "sources" / "terrain_tiles"
URL = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
# name: ((W, S, E, N), tile zoom, pixels across) - extents are repeated in js/map.js
IMAGES = {
    "europe": ((-1.5, 39.0, 24.5, 49.5), 6, 1600),
    "core": ((12.0, 41.5, 22.5, 48.0), 8, 1600),
}
EXAGGERATION = 3.0
AZIMUTH, ALTITUDE = 315.0, 45.0
downloaded = [0, 0]


def tile_xy(lon, lat, z):
    n = 2 ** z
    return ((lon + 180) / 360 * n,
            (1 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2 * n)


def fetch_tile(z, x, y):
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / f"{z}_{x}_{y}.png"
    if not path.exists():
        request = urllib.request.Request(URL.format(z=z, x=x, y=y), headers={"User-Agent": "map-build/1.0"})
        with urllib.request.urlopen(request, timeout=60) as response:
            path.write_bytes(response.read())
        time.sleep(0.1)
    downloaded[0] += 1
    downloaded[1] += path.stat().st_size
    pix = pymupdf.Pixmap(str(path))
    if pix.n != 3 or pix.alpha:
        pix = pymupdf.Pixmap(pymupdf.csRGB, pix, 0)
    s = pix.samples
    # terrarium: elevation = R*256 + G + B/256 - 32768 (metres); the sea is clamped to 0
    return [max(0.0, s[i] * 256 + s[i + 1] + s[i + 2] / 256 - 32768) for i in range(0, len(s), 3)]


def render(name, extent, zoom, width):
    west, south, east, north = extent
    x0, y0 = tile_xy(west, north, zoom)
    x1, y1 = tile_xy(east, south, zoom)
    tiles = {(x, y): fetch_tile(zoom, x, y)
             for x in range(int(x0), int(x1) + 2) for y in range(int(y0), int(y1) + 2)}

    def elevation(lon, lat):
        fx, fy = tile_xy(lon, lat, zoom)
        px, py = fx * 256, fy * 256
        ix, iy = int(px), int(py)
        ax, ay = px - ix, py - iy

        def at(i, j):
            return tiles[i // 256, j // 256][(j % 256) * 256 + i % 256]
        return ((at(ix, iy) * (1 - ax) + at(ix + 1, iy) * ax) * (1 - ay)
                + (at(ix, iy + 1) * (1 - ax) + at(ix + 1, iy + 1) * ax) * ay)

    height = round(width * (north - south) / ((east - west) * math.cos(math.radians((south + north) / 2))))
    dlon, dlat = (east - west) / width, (north - south) / height
    grid = [[elevation(west + (i + .5) * dlon, north - (j + .5) * dlat) for i in range(width)]
            for j in range(height)]
    zenith, azimuth = math.radians(90 - ALTITUDE), math.radians(360 - AZIMUTH + 90)
    out = bytearray(width * height * 4)
    for j in range(height):
        dx = dlon * 111320 * math.cos(math.radians(north - (j + .5) * dlat))
        up, down = max(j - 1, 0), min(j + 1, height - 1)
        for i in range(width):
            left, right = max(i - 1, 0), min(i + 1, width - 1)
            dzdx = (grid[j][right] - grid[j][left]) / ((right - left) * dx) * EXAGGERATION
            dzdy = (grid[up][i] - grid[down][i]) / ((down - up) * dlat * 111320) * EXAGGERATION
            slope = math.atan(math.hypot(dzdx, dzdy))
            shade = (math.cos(zenith) * math.cos(slope)
                     + math.sin(zenith) * math.sin(slope) * math.cos(azimuth - math.atan2(dzdy, -dzdx)))
            d = shade - math.cos(zenith)
            k = (j * width + i) * 4
            alpha = min(1.0, -d * 2.5) * 0.6 if d < 0 else min(1.0, d * 2.5) * 0.35
            out[k:k + 3] = b"\x00\x00\x00" if d < 0 else b"\xff\xff\xff"
            out[k + 3] = (int(alpha * 255) >> 4) << 4
    target = WEB / "img" / f"terrain_{name}.png"
    target.parent.mkdir(exist_ok=True)
    pymupdf.Pixmap(pymupdf.csRGB, width, height, bytes(out), True).save(str(target))
    print(f"  {target.name}: {width}x{height}, {target.stat().st_size // 1024} KB")


def main():
    for name, (extent, zoom, width) in IMAGES.items():
        render(name, extent, zoom, width)
    print(f"  {downloaded[0]} tiles used, {downloaded[1] / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
