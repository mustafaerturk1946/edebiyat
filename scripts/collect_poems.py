#!/usr/bin/env python3
"""Conservative, resumable public-poem archiver. Does not bypass site restrictions."""
import argparse
import json
import re
import time
import urllib.robotparser
from pathlib import Path
from urllib.parse import urljoin, urlparse
import requests
from bs4 import BeautifulSoup

BASE = "https://www.edebiyatdefteri.com"
ACCOUNTS = ("ert-rkcmustafa", "mustafaerturk1")
UA = "EdebiyatArsivi/1.0 (public literary preservation; respectful requests)"
OUT = Path("eserler")
session = requests.Session()
session.headers.update({"User-Agent": UA})
POEM = re.compile(r"/siir/(\d+)/[^?#]+\.html")

def get(url):
    r = session.get(url, timeout=25)
    r.raise_for_status()
    r.encoding = r.apparent_encoding or r.encoding
    time.sleep(2)
    return r.text

def clean(s):
    return re.sub(r"\s+", " ", s).strip()

def extract(html):
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()
    title = soup.find("h1")
    title = clean(title.get_text(" ", strip=True)) if title else ""
    # Keep line breaks; reject ambiguous layouts instead of storing navigation as a poem.
    candidates = []
    for tag in soup.select("article, [itemprop='articleBody'], .siir, .siir-metin, .siir_icerik, .poem, .poem-content"):
        text = tag.get_text("\n", strip=True)
        if len(text) > 60 and len(text.splitlines()) >= 3:
            candidates.append(text)
    if not candidates:
        return title, None
    return title, min(candidates, key=len)

def main(limit):
    OUT.mkdir(exist_ok=True)
    robots = urllib.robotparser.RobotFileParser()
    robots.set_url(BASE + "/robots.txt")
    try:
        robots.read()
    except Exception as e:
        raise SystemExit(f"Cannot verify robots.txt: {e}")
    saved = 0
    for account in ACCOUNTS:
        folder = OUT / account
        folder.mkdir(exist_ok=True)
        seen = set()
        for page in range(1, 120):
            if saved >= limit:
                break
            url = f"{BASE}/uye/{account}/siirleri/" + (f"?sayfa={page}" if page > 1 else "")
            if not robots.can_fetch(UA, url):
                print("Not permitted:", url)
                break
            try:
                soup = BeautifulSoup(get(url), "html.parser")
            except Exception as e:
                print("Listing unavailable:", url, e)
                break
            links = []
            for a in soup.select("a[href]"):
                href = urljoin(BASE, a["href"])
                match = POEM.search(urlparse(href).path)
                if match and match.group(1) not in seen:
                    seen.add(match.group(1))
                    links.append((match.group(1), href))
            if not links:
                print("No poem links:", url)
                break
            for poem_id, href in links:
                if saved >= limit:
                    break
                target = folder / f"{poem_id}.md"
                if target.exists():
                    continue
                if not robots.can_fetch(UA, href):
                    continue
                try:
                    title, body = extract(get(href))
                    if not title or not body:
                        print("Unverified poem structure, skipped:", href)
                        continue
                    metadata = {"account": account, "source": href, "poem_id": poem_id, "title": title}
                    target.write_text("---\n" + "\n".join(f"{k}: {json.dumps(v, ensure_ascii=False)}" for k, v in metadata.items()) + "\n---\n\n# " + title + "\n\n" + body + "\n", encoding="utf-8")
                    saved += 1
                    print("Saved:", target)
                except Exception as e:
                    print("Failed:", href, e)
            if len(links) < 5:
                break
    print(f"New poems saved: {saved}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--limit", type=int, default=100)
    main(parser.parse_args().limit)
