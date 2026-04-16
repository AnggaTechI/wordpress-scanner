<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=220&text=Fast%20WordPress%20Detector&fontAlign=50&fontAlignY=40&color=0:0f172a,50:1e3a8a,100:38bdf8&fontColor=ffffff&animation=fadeIn" width="100%" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&size=24&pause=1000&color=38BDF8&center=true&vCenter=true&width=900&lines=Fast+Async+WordPress+Detector;Bulk+Target+Scanning+with+Python;Fingerprint-Based+Detection;Simple+CLI+%7C+Clean+Output+%7C+High+Speed" alt="Typing SVG" />

<p>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/AIOHTTP-Async-0ea5e9?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Active-22c55e?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Use-Authorized%20Only-ef4444?style=for-the-badge" />
</p>

<p>
  <b>Fast, lightweight, and fingerprint-based WordPress detector built for bulk target scanning.</b>
</p>

</div>

---

## ✨ About

**Fast WordPress Detector** is a Python-based tool designed to quickly identify whether a website is running **WordPress**.

Built with **asyncio** and **aiohttp**, this scanner is optimized for speed, low overhead, and simple bulk processing.
It reads targets from a file, scans them concurrently, and saves detected WordPress sites into an output file automatically.

---

## 🔥 Main Features

- ⚡ Fast asynchronous scanning
- 🎯 WordPress fingerprint-based detection
- 📂 Reads bulk targets from file
- 🧹 Skips duplicates automatically
- 🌐 Auto-normalizes target URLs
- 📝 Saves detected WordPress sites to output file
- 📊 Clean progress and summary output
- 🔧 Adjustable concurrent workers

---

## 🧠 Detection Logic

This tool checks several common WordPress indicators, including:

- `meta generator` tag
- `/wp-content/`
- `/wp-includes/`
- `/wp-json/`
- `xmlrpc.php`
- `wp-login.php`
- Headers such as `X-Pingback` and `Link`

This makes detection both **fast** and **practical** for large target lists.

---

## 🛠 Requirements

Install dependency first:

```bash
pip install aiohttp
```

Python version:

```bash
Python 3.x
```

---

## 🚀 Usage

Run the script:

```bash
python scanner.py
```

> Replace `scanner.py` with your actual script filename.

After running, the tool will ask for:

- Target list file path
- Concurrent workers
- Output file name

---

## 📁 Target List Example

```txt
example.com
https://target.com
blog.domain.net
sub.site.org
```

Lines beginning with `#` are ignored.

---

## 🖥 Example CLI Preview

```bash
============================================================
  Fast WordPress Detector
  https://github.com/AnggaTechI
============================================================
Path file list target: targets.txt
Concurrent workers (default 100, aman 50-200): 100
Nama file output (default: wordpress.txt): wordpress.txt
```

---

## 📤 Example Output

Detected WordPress sites will be saved like this:

```txt
https://example.com
https://target-site.net
https://blog.domain.org
```

---

## ⚙ Workflow

```mermaid
graph TD
    A[Load target list] --> B[Normalize targets]
    B --> C[Remove duplicates]
    C --> D[Scan concurrently]
    D --> E[Check WordPress fingerprints]
    E --> F[Save valid WordPress targets]
    F --> G[Show summary]
```

---

## 🌊 Why This Tool?

Because sometimes you just need a **simple**, **fast**, and **clean** detector without unnecessary complexity.

This project is focused on:

- speed
- clarity
- minimal dependencies
- practical bulk scanning

---

## 📌 Notes

- Targets without `http://` or `https://` will automatically use `https://`
- Only unique targets are processed
- Invalid targets are skipped
- Worker value is limited for safer performance control

---

## ⚠ Disclaimer

This project is intended for:

- authorized security testing
- research
- asset identification
- educational purposes

Do **not** use this tool on systems you do not own or do not have permission to test.

The author is **not responsible** for misuse.

---

## 👨‍💻 Author

**AnggaTechI**  
GitHub: `https://github.com/AnggaTechI`

---

## 💫 Optional Animated Footer

<div align="center">
  <img src="https://capsule-render.vercel.app/api?type=waving&section=footer&height=140&color=0:38bdf8,50:1e3a8a,100:0f172a" width="100%" />
</div>

