<div align="center">

# 📡 Europe mesh live

**An animated, full-screen map of the MeshCore LoRa mesh across the UK and Europe, built to leave open on your desktop.**

Real node positions, glowing packet animations, route tracing and an ambient screensaver mode, all in one HTML file with no build step.

[**▶ Open the live map**](https://sonnysrage.github.io/mesh-live-map/) · [All of Europe](https://sonnysrage.github.io/mesh-live-map/?europe) · [Demo network](https://sonnysrage.github.io/mesh-live-map/?sample) · [How it works](#how-it-works)

![Europe mesh live, showing the whole of Europe](docs/screenshots/hero.jpg)

</div>

---

## ✨ Highlights

<img src="docs/screenshots/pulses.gif" align="right" width="360" alt="Packets pulsing across the UK mesh">

- **Real nodes.** Repeaters, companions, room servers and sensors come from the public [MeshCore Map](https://map.meshcore.io), refreshed every 30 minutes.
- **Signals you can watch.** Each packet is a glowing pulse that travels hop by hop, and every node ripples when it hears one.
- **Four kinds of traffic**, each in its own colour: channel floods, direct messages, ACKs and adverts.
- **Trace a route** between any two nodes and see the hops, distances and signal on each link.
- **Ambient mode** fades the panels away, shows a big clock and slowly tours the busiest parts of Europe.
- **Quick and light.** It's plain HTML, CSS and JavaScript on one canvas, with a static render cache, so it stays smooth with 10,000 or more nodes.

<br clear="right">

---

## 🖼️ Screenshots

### The UK backbone
Hilltop repeaters link the regions together, with direct messages (pink) and ACKs (green) travelling over them.

![UK view with glowing nodes and packet pulses](docs/screenshots/uk.jpg)

### Trace a route anywhere
Click a node, pick a destination and press **Trace**. You get the hop list with SNR and distance for each link, and **Ping along this route** sends a packet down it.

![Route trace from Leek to Edinburgh](docs/screenshots/trace.jpg)

### Zoom right in
Zoomed in, nodes get full icons and names: diamonds for repeaters, circles for companions, squares for room servers and hexagons for sensors.

![Leek and the Staffordshire Moorlands up close](docs/screenshots/leek.jpg)

### Across the Channel
A long radio link joins Canterbury to Calais, and dashed animated internet bridges join the regional meshes. This is how the demo network works; with live data, links are estimated from range, so there are no bridges.

![The Channel crossing between Kent and Calais](docs/screenshots/channel.jpg)

### Four zoomed-out styles
Pick **Glow**, **Hex grid**, **Dots** or **Bubbles** from the bottom bar. Here's the hex grid:

![Hex grid style over the UK](docs/screenshots/hex.jpg)

### Ambient mode
Press **A**, or click **Ambient** in the top bar. The panels fade out, a big clock and a ticker of the latest message appear, and the camera drifts around the map.

![Ambient mode with a large clock](docs/screenshots/ambient.jpg)

> The screenshots show the built-in demo network. The live site shows real nodes once the data job has run.

---

## 🧭 Features

| | |
| --- | --- |
| 🔴 **Live node data** | Real node positions and types from map.meshcore.io, covering nodes heard in the last 30 days. The top bar shows a *Live nodes · updated HH:MM* tag. |
| 🇬🇧 **UK first, Europe on demand** | The map opens on the UK and Ireland (about 4,000 nodes), which is quick on any computer. **Load all of Europe** in the top bar switches to around 30,000 nodes, and **Back to UK only** switches back. |
| 💫 **Packet animation** | Pulses with trails along curved links, ripples as nodes hear packets, and links that light up as they carry traffic. |
| 🛰️ **MeshCore-style routing** | Channel messages flood a few hops. The first direct message floods to find a route; after that it follows the learned path, and an ACK comes back the same way. |
| 🔍 **Search** | Press **/**, type a name, and the map flies to that node. |
| 📍 **Node details** | Type, when it was last heard on the real mesh, every estimated neighbour with signal bars, and packet counts. |
| 🧵 **Route tracing** | Dashed animated path, hop list, total distance, and a ping button. |
| 📈 **Live stats** | Packets per minute, activity chart for the last 2 minutes, busiest repeaters, longest route and average hops. |
| 🧾 **Packet log** | Every message as it happens. Click one to fly to the node that sent it. |
| 🗺️ **Mini-map** | Shows where you are. Click it to jump. |
| 🌍 **Region jumps** | Europe, UK, Scotland, North of England, Leek & the Moorlands, Midlands, Wales, London, South West, Northern Ireland, Channel crossing, Benelux, France, Germany & Central, Nordics, Iberia, Italy. |
| 🎛️ **Filters** | Show or hide channel, direct, ACK and advert traffic. |
| 🌙 **Ambient mode** | A screensaver tour with a big clock and message ticker. |
| 💾 **Remembers your setup** | Speed, traffic level, filters and zoomed-out style are saved in your browser. |
| 📱 **Works on phones** | The panels stack under the map on small screens. |

### ⌨️ Keyboard shortcuts

| Key | Action |
| --- | --- |
| `Space` | Pause or play |
| `/` | Search nodes |
| `F` | Fit all of Europe |
| `A` | Ambient mode |
| `+` / `−` | Zoom |
| `Esc` | Clear selection or leave ambient mode |

---

## ⚙️ How it works

```
 map.meshcore.io API ──► GitHub Action (every 30 min) ──► data/nodes.json ──► index.html on GitHub Pages
                         scripts/fetch_nodes.py            (Europe, slimmed)     draws the map in your browser
```

1. **`.github/workflows/update-nodes.yml`** runs every 30 minutes, and whenever the script or workflow changes.
2. **`scripts/fetch_nodes.py`** downloads the public node list, keeps nodes in Europe that were heard in the last 30 days, and slims each one to `[name, type, lat, lon, last_heard]`. It writes two files: `data/nodes-uk.json` (UK and Ireland, loaded by default) and `data/nodes.json` (all of Europe). If the API is down, it keeps the previous files.
3. The job commits the files only if they've changed, and GitHub Pages republishes the site.
4. **`index.html`** loads the UK file, or the Europe file when the address ends in `?europe`. If neither has data, the page falls back to the built-in demo network.

### What's real and what's simulated

| | |
| --- | --- |
| ✅ **Real** | Node names, positions, types (companion, repeater, room server, sensor) and when each was last heard. |
| 📐 **Estimated** | Links between nodes, based on distance: repeaters up to 35 km apart, and each companion to its 3 nearest repeaters. |
| 🎲 **Simulated** | Message traffic, packet counts and signal figures. The public map doesn't publish real messages. |

Add **`?sample`** to the address to see the demo network, which has about 500 nodes on real UK hills and around 31 European cities.

---

## 🚀 Run your own copy

1. **Fork** this repo, or use it as a template.
2. **Turn on Pages:** go to **Settings → Pages**, set Source to *Deploy from a branch*, choose `main` and `/ (root)`, then Save.
3. **Allow the data job to commit:** go to **Settings → Actions → General → Workflow permissions** and choose *Read and write permissions*.
4. **Run the first update:** go to **Actions → Update live nodes → Run workflow**.
5. After a minute or two, open `https://<your-user>.github.io/mesh-live-map/`.

### Run it locally

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

Opening the file directly with `file://` won't work, because the page has to fetch `land.json` and `data/nodes.json`.

### Tweak it

| Setting | Where |
| --- | --- |
| Area covered, and how old a node can be | `BBOX`, `UK_BBOX` and `MAX_AGE_DAYS` in `scripts/fetch_nodes.py` |
| How often data refreshes | `cron` in `.github/workflows/update-nodes.yml` |
| Link ranges in live mode | `RNG` in `index.html` (`rr` = repeater to repeater, `ro` = repeater to other) |
| Colours | `--cyan`, `C` and `TCOL` in `index.html` |
| Region jump list | `VIEWS` in `index.html`, plus the `<select id="jump">` options |

---

## 📁 Files

| Path | What it is |
| --- | --- |
| `index.html` | The whole app, with no build step |
| `land.json` | Coastlines and borders (Natural Earth, via world-atlas) |
| `data/nodes-uk.json` | UK and Ireland nodes, loaded by default |
| `data/nodes.json` | All of Europe, loaded by **Load all of Europe** |
| `scripts/fetch_nodes.py` | Fetches and slims the node list |
| `.github/workflows/update-nodes.yml` | Runs the fetch every 30 minutes |
| `docs/screenshots/` | Images used in this README |

---

## 🙏 Credits

- **Node data:** [MeshCore Map](https://map.meshcore.io) by recrof and the MeshCore community ([map.meshcore.dev](https://github.com/meshcore-dev/map.meshcore.dev), MIT licence). Please be kind to their API and keep the refresh at 30 minutes or longer.
- **Coastlines and borders:** [Natural Earth](https://www.naturalearthdata.com/), via [world-atlas](https://github.com/topojson/world-atlas).
- **Fonts:** Sora and Inter from Google Fonts.

Made for the MeshCore community. 📻
