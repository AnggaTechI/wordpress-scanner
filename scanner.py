#!/usr/bin/env python3
"""
Fast WordPress Detector
https://github.com/AnggaTechI
Authorized use only.
"""

import asyncio
import re
import sys
import time
from urllib.parse import urlparse

import aiohttp

USER_AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 " \
             "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

REQUEST_TIMEOUT = 8
TARGET_TIMEOUT = 20

def normalize_base(base: str) -> str:
    base = base.strip().rstrip("/")
    if not base:
        return None
    if not base.startswith(("http://", "https://")):
        base = "https://" + base
    parsed = urlparse(base)
    if not parsed.netloc:
        return None
    return f"{parsed.scheme}://{parsed.netloc}"


async def fetch_text(session, url, max_bytes=100_000):
    try:
        async with session.get(
            url,
            headers={"User-Agent": USER_AGENT},
            timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT),
            allow_redirects=True,
            ssl=False,
        ) as resp:
            # Baca body terbatas aja
            body = b""
            async for chunk in resp.content.iter_chunked(16384):
                body += chunk
                if len(body) >= max_bytes:
                    break
            return resp.status, dict(resp.headers), body.decode("utf-8", errors="ignore")
    except Exception:
        return None, None, None


async def fetch_head_or_small(session, url):
    try:
        async with session.get(
            url,
            headers={"User-Agent": USER_AGENT},
            timeout=aiohttp.ClientTimeout(total=REQUEST_TIMEOUT),
            allow_redirects=True,
            ssl=False,
        ) as resp:
            body = await resp.content.read(20_000)
            return resp.status, dict(resp.headers), body.decode("utf-8", errors="ignore")
    except Exception:
        return None, None, None


async def is_wordpress(session, base: str) -> bool:
    status, headers, body = await fetch_text(session, base, max_bytes=120_000)
    if body is None:
        return False

    body_lower = body.lower()
    strong_signals = 0

    if re.search(r'<meta[^>]+name=["\']generator["\'][^>]+content=["\'][^"\']*wordpress',
                 body, re.IGNORECASE):
        return True

    if "/wp-content/" in body_lower or "/wp-includes/" in body_lower:
        strong_signals += 1

    if headers:
        xpb = headers.get("X-Pingback", "") or headers.get("x-pingback", "")
        if "xmlrpc.php" in xpb.lower():
            strong_signals += 1

        link_hdr = headers.get("Link", "") or headers.get("link", "")
        if "wp-json" in link_hdr.lower():
            strong_signals += 1

    if "/wp-json" in body_lower:
        strong_signals += 1

    if strong_signals >= 2:
        return True

    status, _, body = await fetch_text(session, base + "/wp-json/", max_bytes=20_000)
    if status == 200 and body:
        if ('"namespaces"' in body and "wp/v2" in body) or '"name"' in body[:500]:
            return True
    if strong_signals >= 1:
        xmlrpc_task = asyncio.create_task(fetch_head_or_small(session, base + "/xmlrpc.php"))
        login_task = asyncio.create_task(fetch_head_or_small(session, base + "/wp-login.php"))

        xmlrpc_result, login_result = await asyncio.gather(xmlrpc_task, login_task)

        x_status, _, x_body = xmlrpc_result
        if x_status in (200, 405) and x_body and \
                "xml-rpc server accepts post requests only" in x_body.lower():
            return True

        l_status, _, l_body = login_result
        if l_status == 200 and l_body and \
                ("user_login" in l_body.lower() or "wp-submit" in l_body.lower()):
            return True

    return False


async def check_target(session, target: str, sem: asyncio.Semaphore,
                       out_file, counters: dict, total: int):
    async with sem:
        base = normalize_base(target)
        if not base:
            counters["done"] += 1
            return

        try:
            result = await asyncio.wait_for(
                is_wordpress(session, base),
                timeout=TARGET_TIMEOUT,
            )
        except asyncio.TimeoutError:
            result = False
        except Exception:
            result = False

        counters["done"] += 1
        if result:
            counters["wp"] += 1
            out_file.write(base + "\n")
            out_file.flush()
            print(f"[+] [{counters['done']}/{total}] {base}")
        else:
            if counters["done"] % 100 == 0 or counters["done"] == total:
                print(f"[ ] [{counters['done']}/{total}] wp={counters['wp']}")


async def run_scan(targets: list, workers: int, output_path: str):
    connector = aiohttp.TCPConnector(
        limit=workers * 2,
        limit_per_host=5,
        ttl_dns_cache=300,
        use_dns_cache=True,
        ssl=False,
    )

    sem = asyncio.Semaphore(workers)
    counters = {"done": 0, "wp": 0}

    async with aiohttp.ClientSession(connector=connector) as session:
        with open(output_path, "w", encoding="utf-8") as out_file:
            tasks = [
                check_target(session, t, sem, out_file, counters, len(targets))
                for t in targets
            ]
            await asyncio.gather(*tasks, return_exceptions=True)

    return counters


def load_targets(path: str) -> list:
    targets = []
    seen = set()
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line not in seen:
                seen.add(line)
                targets.append(line)
    return targets


def main():
    print("=" * 60)
    print("  Fast WordPress Detector ")
    print("  https://github.com/AnggaTechI")
    print("=" * 60)

    input_file = input("Path file list target: ").strip()
    if not input_file:
        print("[-] Path file tidak boleh kosong")
        sys.exit(1)

    try:
        targets = load_targets(input_file)
    except IOError as e:
        print(f"[-] Gagal baca file: {e}")
        sys.exit(1)

    if not targets:
        print("[-] File kosong")
        sys.exit(1)

    workers_input = input("Concurrent workers (default 100, aman 50-200): ").strip()
    try:
        workers = int(workers_input) if workers_input else 100
        workers = max(1, min(workers, 500))
    except ValueError:
        workers = 100

    output_file = input("Nama file output (default: wordpress.txt): ").strip() \
                  or "wordpress.txt"

    print(f"\n[i] Loaded    : {len(targets):,} target(s)")
    print(f"[i] Workers   : {workers}")
    print(f"[i] Output    : {output_file}")
    print(f"[i] Mulai scan...\n")

    start = time.time()

    try:
        counters = asyncio.run(run_scan(targets, workers, output_file))
    except KeyboardInterrupt:
        print("\n[!] Interrupted")
        sys.exit(1)

    elapsed = time.time() - start
    rate = len(targets) / elapsed if elapsed > 0 else 0

    print("\n" + "=" * 60)
    print(f"[i] Selesai dalam   : {elapsed:.1f} detik")
    print(f"[i] Speed           : {rate:.1f} target/detik")
    print(f"[i] Total diproses  : {counters['done']:,}")
    print(f"[+] WordPress       : {counters['wp']:,}")
    print(f"[i] Hasil di file   : {output_file}")
    print("=" * 60)


if __name__ == "__main__":
    main()
