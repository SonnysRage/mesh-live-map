<div align="center">

# 📡 UK mesh live

**An animated, full-screen map of the MeshCore LoRa mesh across the UK, built to leave open on your desktop.**

Thousands of real nodes, glowing packet animations, town and city names, route tracing and an ambient screensaver mode, all in one HTML file with no build step.

[**▶ Open the live map**](https://sonnysrage.github.io/mesh-live-map/) · [How to install it as a desktop app](#-install-as-a-desktop-app) · [How it works](#how-it-works) · [Run your own](#-run-your-own-copy)

![UK mesh live, showing the whole of the UK](docs/screenshots/hero.jpg)

</div>

---

## ✨ Highlights

<img src="docs/screenshots/pulses.gif" align="right" width="300" alt="Packets pulsing across the UK mesh">

- **Real UK nodes.** Repeaters, companions, room servers and sensors across Great Britain, Northern Ireland and the Isle of Man come from the public [MeshCore Map](https://map.meshcore.io), refreshed every 30 minutes.
- **Town and city names** appear as you zoom in, from the big cities at country level down to small towns up close.
- **Signals you can watch.** Each packet is a glowing pulse that travels hop by hop, and every node ripples when it hears one.
- **Four kinds of traffic**, each in its own colour: channel floods, direct messages, ACKs and adverts.
- **Trace a route** between any two nodes and see the hops, distances and signal on each link.
- **Ambient mode** fades the panels away, shows a big clock and slowly tours the UK.
- **Quick and light.** It's plain HTML, CSS and JavaScript on one canvas, and runs at a smooth frame rate with every UK node loaded.

<br clear="right">

---

## 🖥️ Install as a desktop app

The map installs as a proper app on Windows, macOS, Linux and ChromeOS, with its own window, a Start menu or Dock entry and a taskbar icon. It still updates itself, with fresh nodes every 30 minutes.

1. Open the [live map](https://sonnysrage.github.io/mesh-live-map/) in **Chrome** or **Edge**.
2. On the map (not this README), click **Install app** in the top bar. If your browser doesn't offer it straight away, the button shows where to find **Install** in the browser menu.
3. Click **Install**.

To go straight into the screensaver tour, right-click the app's taskbar icon and choose **Ambient mode**. If it was offline at the last launch, it opens with the last nodes it downloaded.

---

## 🖼️ Screenshots

### Town names as you zoom
Cities show at country level, and towns appear as you zoom in. Every diamond is a real repeater.

![The North of England with town names and real repeaters](docs/screenshots/north.jpg)

### London up close
Zoom in far enough and every node gets its icon and real name.

![London with real node names](docs/screenshots/london.jpg)

### Trace a route anywhere
Click a node, pick a destination and press **Trace**. You get the hop list with SNR and distance for each link, and **Ping along this route** sends a packet down it.

![A traced route across the North West](docs/screenshots/trace.jpg)

### Around Leek and the Staffordshire Moorlands
![Leek and the Moorlands with real repeaters](docs/screenshots/leek.jpg)

### Four zoomed-out styles
Pick **Glow**, **Hex grid**, **Dots** or **Bubbles** from the bottom bar. Here's the hex grid:

![Hex grid style over the UK](docs/screenshots/hex.jpg)

### Ambient mode
Press **A**, or click **Ambient** in the top bar. The panels fade out, a big clock and a ticker of the latest message appear, and the camera drifts around the UK.

![Ambient mode over Northern Ireland](docs/screenshots/ambient.jpg)

---

## 🧭 Features

| | |
| --- | --- |
| 🔴 **Live node data** | Real UK node positions and types from map.meshcore.io, covering nodes heard in the last 30 days. The top bar shows a *Live nodes · updated HH:MM* tag. |
| 🏙️ **Town and city names** | About 2,600 places from GeoNames, shown in five size bands as you zoom. Toggle them with **Towns** in the bottom bar. |
| 💫 **Packet animation** | Pulses with trails along curved links, ripples as nodes hear packets, and links that light up as they carry traffic. |
| 🛰️ **MeshCore-style routing** | Channel messages flood a few hops. The first direct message floods to find a route; after that it follows the learned path, and an ACK comes back the same way. |
| 🔍 **Search** | Press **/**, type a name, and the map flies to that node. |
| 📍 **Node details** | Type, when it was last heard on the real mesh, every estimated neighbour with signal bars, and packet counts. |
| 🧵 **Route tracing** | Dashed animated path, hop list, total distance, and a ping button. |
| 📈 **Live stats** | Packets per minute, activity chart for the last 2 minutes, busiest repeaters, longest route and average hops. |
| 🧾 **Packet log** | Every message as it happens. Click one to fly to the node that sent it. |
| 🗺️ **Mini-map** | Shows where you are. Click it to jump. |
| 🌍 **Region jumps** | Whole UK, Scotland, North of England, Leek & the Moorlands, Midlands, Wales, London, South West, Northern Ireland. |
| 🎛️ **Filters** | Show or hide channel, direct, ACK and advert traffic. |
| 🌙 **Ambient mode** | A screensaver tour with a big clock and message ticker. |
| 💾 **Remembers your setup** | Speed, traffic level, filters and zoomed-out style are saved in your browser. |
| 🖥️ **Desktop app** | Install it from Chrome or Edge for its own window and taskbar icon, with an **Ambient mode** shortcut. |
| 📱 **Works on phones** | The panels stack under the map on small screens. |

### ⌨️ Keyboard shortcuts

| Key | Action |
| --- | --- |
| `Space` | Pause or play |
| `/` | Search nodes |
| `F` | Fit the whole UK |
| `A` | Ambient mode |
| `+` / `−` | Zoom |
| `Esc` | Clear selection or leave ambient mode |

---

## ⚙️ How it works

```
 map.meshcore.io API ──► GitHub Action (every 30 min) ──► data/nodes-uk.json ──► index.html on GitHub Pages
                         scripts/fetch_nodes.py             (UK only, slimmed)     draws the map in your browser
```

1. **`.github/workflows/update-nodes.yml`** runs every 30 minutes, and whenever the script or workflow changes.
2. **`scripts/fetch_nodes.py`** downloads the public node list and keeps UK nodes heard in the last 30 days. It uses a UK bounding box, then drops anything inside the Republic of Ireland, France or Belgium. Each node is slimmed to `[name, type, lat, lon, last_heard]`. If the API is down, it keeps the previous file.
3. The job commits **`data/nodes-uk.json`** only if it has changed, and GitHub Pages republishes the site.
4. **`index.html`** loads that file, along with `data/places-uk.json` for town names. If there's no node data, the page falls back to a built-in demo network.

### What's real and what's simulated

| | |
| --- | --- |
| ✅ **Real** | Node names, positions, types (companion, repeater, room server, sensor) and when each was last heard. |
| 📐 **Estimated** | Links between nodes, based on distance: each repeater to its 6 nearest repeaters within 35 km, and each companion to its 3 nearest repeaters. |
| 🎲 **Simulated** | Message traffic, packet counts and signal figures. The public map doesn't publish real messages. |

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

Opening the file directly with `file://` won't work, because the page has to fetch its data files.

### Tweak it

| Setting | Where |
| --- | --- |
| Area covered, and how old a node can be | `BBOX` and `MAX_AGE_DAYS` in `scripts/fetch_nodes.py` |
| Countries excluded from the box | `scripts/exclude_shapes.json` |
| How often data refreshes | `cron` in `.github/workflows/update-nodes.yml` |
| Link ranges | `RNG` in `index.html` (`rr` = repeater to repeater, `ro` = repeater to other) |
| When town names appear | `PMIN` in `index.html` (zoom level for each size band) |
| Colours | `--cyan`, `C` and `TCOL` in `index.html` |
| Region jump list | `VIEWS` in `index.html`, plus the `<select id="jump">` options |

---

## 📁 Files

| Path | What it is |
| --- | --- |
| `index.html` | The whole app, with no build step |
| `manifest.webmanifest`, `sw.js`, `icons/` | Make the site installable as a desktop app, and let it open offline |
| `land.json` | Coastlines and borders (Natural Earth, via world-atlas) |
| `data/nodes-uk.json` | The latest UK nodes, written by the data job |
| `data/places-uk.json` | UK town and city names with size bands (GeoNames) |
| `scripts/fetch_nodes.py` | Fetches and slims the node list |
| `scripts/exclude_shapes.json` | Republic of Ireland, France and Belgium outlines, used to trim the UK box |
| `.github/workflows/update-nodes.yml` | Runs the fetch every 30 minutes |
| `docs/screenshots/` | Images used in this README |

---

## 🙏 Credits

- **Node data:** [MeshCore Map](https://map.meshcore.io) by recrof and the MeshCore community ([map.meshcore.dev](https://github.com/meshcore-dev/map.meshcore.dev), MIT licence). Please be kind to their API and keep the refresh at 30 minutes or longer.
- **Town and city names:** [GeoNames](https://www.geonames.org/) (CC BY 4.0), via [all-the-cities](https://github.com/zeke/all-the-cities).
- **Coastlines and borders:** [Natural Earth](https://www.naturalearthdata.com/), via [world-atlas](https://github.com/topojson/world-atlas).
- **Fonts:** Sora and Inter from Google Fonts.

Made for the MeshCore community. 📻
