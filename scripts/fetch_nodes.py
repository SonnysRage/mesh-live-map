"""Fetch public MeshCore nodes in the UK from the MeshCore Map API and save a slim copy for the page.

Keeps nodes inside the UK bounding box (Great Britain, Northern Ireland, Isle of Man), drops any that fall
inside the Republic of Ireland, France or Belgium, and writes data/nodes-uk.json as:
  {"updated": ISO time, "source": url, "count": n,
   "nodes": [[name, type, lat, lon, last_heard_epoch], ...]}
type: 1 companion, 2 repeater, 3 room server, 4 sensor.
If every source fails, the previous file is left untouched.
"""
import json, os, sys, time, urllib.request
from datetime import datetime, timezone

SOURCES = [
    "https://map.meshcore.io/api/v1/nodes",
    "https://map.meshcore.io/api/v1/nodes?binary=1&short=1",
    "https://meshcore.dev/api/v1/nodes",
]
SHORT = {"pk": "public_key", "t": "type", "n": "adv_name", "la": "last_advert",
         "id": "inserted_date", "ud": "updated_date", "p": "params", "l": "link", "s": "source"}
BBOX = (-11.0, 49.8, 2.1, 61.0)           # lon_min, lat_min, lon_max, lat_max (UK)
MAX_AGE_DAYS = 30                          # drop nodes not heard for this long
OUT = "data/nodes-uk.json"
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "exclude_shapes.json"), encoding="utf-8") as f:
    EXCLUDE = [r["ring"] for r in json.load(f)]   # [[lon, lat], ...] rings for Ireland, France, Belgium


def inside(lon, lat, ring):
    hit, j = False, len(ring) - 1
    for i in range(len(ring)):
        xi, yi = ring[i]
        xj, yj = ring[j]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi:
            hit = not hit
        j = i
    return hit


def in_uk(lat, lon):
    return not any(inside(lon, lat, r) for r in EXCLUDE)


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "mesh-live-map (GitHub Action, every 30 min)",
                                               "Accept": "application/json, application/x-msgpack, */*"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read(), r.headers.get("Content-Type", "")


def decode(raw, ctype):
    head = raw[:1]
    if "json" in ctype or head in (b"[", b"{"):
        return json.loads(raw.decode("utf-8"))
    import msgpack
    return msgpack.unpackb(raw, raw=False, strict_map_key=False)


def as_list(data):
    if isinstance(data, list):
        return data
    if isinstance(data, dict):
        for k in ("nodes", "data", "items", "results"):
            if isinstance(data.get(k), list):
                return data[k]
    raise ValueError(f"unexpected payload shape: {type(data)}")


def to_epoch(v):
    if v is None:
        return 0
    if isinstance(v, (int, float)):
        return int(v / 1000 if v > 1e12 else v)
    try:
        return int(datetime.fromisoformat(str(v).replace("Z", "+00:00")).timestamp())
    except ValueError:
        return 0


def num(*vals):
    for v in vals:
        if isinstance(v, (int, float)):
            return float(v)
        try:
            if v is not None:
                return float(v)
        except (TypeError, ValueError):
            pass
    return None


def normalise(items):
    now, out = time.time(), {}
    for raw in items:
        if not isinstance(raw, dict):
            continue
        n = {SHORT.get(k, k): v for k, v in raw.items()}
        lat = num(n.get("lat"), n.get("adv_lat"), n.get("latitude"))
        lon = num(n.get("lon"), n.get("adv_lon"), n.get("lng"), n.get("longitude"))
        if lat is None or lon is None or (abs(lat) < 0.01 and abs(lon) < 0.01):
            continue
        if not (BBOX[0] <= lon <= BBOX[2] and BBOX[1] <= lat <= BBOX[3]) or not in_uk(lat, lon):
            continue
        seen = max(to_epoch(n.get("updated_date")), to_epoch(n.get("last_advert")), to_epoch(n.get("inserted_date")))
        if seen and now - seen > MAX_AGE_DAYS * 86400:
            continue
        try:
            t = int(n.get("type") or 1)
        except (TypeError, ValueError):
            t = 1
        name = str(n.get("adv_name") or n.get("name") or "Unnamed node").strip()[:48]
        key = n.get("public_key")
        key = key.hex() if isinstance(key, (bytes, bytearray)) else str(key or f"{name}{lat}{lon}")
        prev = out.get(key)
        if prev is None or seen > prev[4]:
            out[key] = [name, t if t in (1, 2, 3, 4) else 1, round(lat, 4), round(lon, 4), seen]
    return list(out.values())


def main():
    for url in SOURCES:
        try:
            raw, ctype = get(url)
            items = as_list(decode(raw, ctype))
            if items and isinstance(items[0], dict):
                print(f"{url}: {len(items)} items, keys of first: {sorted(items[0].keys())}")
            nodes = normalise(items)
            print(f"{url}: kept {len(nodes)} UK nodes heard in the last {MAX_AGE_DAYS} days")
            if len(nodes) < 20:
                continue
            stamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
            with open(OUT, "w", encoding="utf-8") as f:
                json.dump({"updated": stamp, "source": url, "count": len(nodes), "nodes": nodes},
                          f, ensure_ascii=False, separators=(",", ":"))
            print(f"wrote {len(nodes)} UK nodes")
            return 0
        except Exception as e:  # try the next source
            print(f"{url}: failed: {e}", file=sys.stderr)
    print("No source worked; keeping the previous data/nodes-uk.json", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
