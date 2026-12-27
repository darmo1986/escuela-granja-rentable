#!/usr/bin/env python3
"""Audita URLs HTML del sitemap público con solicitudes de solo lectura.

No sigue enlaces fuera del sitemap ni descarga imágenes, hojas de estilo o scripts.
La salida contiene únicamente metadatos de página y enlaces internos.
"""
from __future__ import annotations

import csv
import time
import threading
import urllib.error
import urllib.parse
import urllib.request
import urllib.robotparser
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path

BASE = "https://granjarentable.com"
SITEMAP = BASE + "/sitemap.xml"
ROBOTS = BASE + "/robots.txt"
AGENT = "GranjaRentableSEOAudit/1.0"
MAX_WORKERS = 3
MIN_REQUEST_GAP = 0.20
TIMEOUT = 20

_request_lock = threading.Lock()
_last_request = 0.0


def throttle() -> None:
    global _last_request
    with _request_lock:
        now = time.monotonic()
        wait = MIN_REQUEST_GAP - (now - _last_request)
        if wait > 0:
            time.sleep(wait)
        _last_request = time.monotonic()


def get(url: str) -> tuple[int, str, str, dict[str, str], bytes]:
    throttle()
    req = urllib.request.Request(url, headers={"User-Agent": AGENT, "Accept": "text/html,application/xml,text/plain;q=0.9,*/*;q=0.1"})
    try:
        with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
            return response.status, response.geturl(), response.headers.get("Content-Type", ""), dict(response.headers.items()), response.read()
    except urllib.error.HTTPError as exc:
        return exc.code, exc.geturl(), exc.headers.get("Content-Type", ""), dict(exc.headers.items()), exc.read(200_000)
    except Exception as exc:
        return 0, url, type(exc).__name__ + ": " + str(exc), {}, b""


def norm(url: str) -> str:
    p = urllib.parse.urlsplit(urllib.parse.urljoin(BASE, url))
    host = (p.hostname or "").lower()
    if host == "www.granjarentable.com":
        host = "granjarentable.com"
    path = urllib.parse.unquote(p.path or "/")
    return urllib.parse.urlunsplit((p.scheme.lower(), host, path, "", ""))


class PageParser(HTMLParser):
    COMMON_TAGS = {"header", "nav", "footer"}
    COMMON_CLASS_WORDS = {"header", "nav", "navbar", "menu", "footer", "social", "wa-float"}

    def __init__(self, page_url: str):
        super().__init__(convert_charrefs=True)
        self.page_url = page_url
        self.in_head = True
        self.in_title = False
        self.title_parts: list[str] = []
        self.description = ""
        self.robots = ""
        self.canonicals: list[str] = []
        self.h1_parts: list[str] = []
        self.h1s: list[str] = []
        self.current_h1: list[str] | None = None
        self.links_all: set[str] = set()
        self.links_body: set[str] = set()
        self.stack: list[tuple[str, bool]] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        a = dict(attrs)
        if tag == "body":
            self.in_head = False
        classes = set((a.get("class") or "").lower().replace("_", "-").split())
        ident = (a.get("id") or "").lower().replace("_", "-")
        skip_here = tag in self.COMMON_TAGS or bool(classes & self.COMMON_CLASS_WORDS) or any(word in ident for word in self.COMMON_CLASS_WORDS)
        inherited = self.stack[-1][1] if self.stack else False
        self.stack.append((tag, inherited or skip_here))
        if tag == "title" and self.in_head:
            self.in_title = True
        if tag == "meta":
            name = (a.get("name") or "").lower()
            if name == "description" and not self.description:
                self.description = a.get("content") or ""
            if name == "robots" and not self.robots:
                self.robots = a.get("content") or ""
        if tag == "link" and "canonical" in (a.get("rel") or "").lower().split():
            if a.get("href"):
                self.canonicals.append(urllib.parse.urljoin(self.page_url, a["href"]))
        if tag == "h1":
            self.current_h1 = []
        if tag == "a" and a.get("href"):
            href = urllib.parse.urljoin(self.page_url, a["href"])
            parsed = urllib.parse.urlsplit(href)
            if parsed.scheme in ("http", "https") and (parsed.hostname or "").lower() in {"granjarentable.com", "www.granjarentable.com"}:
                target = norm(href)
                self.links_all.add(target)
                if not (self.stack[-1][1] if self.stack else False):
                    self.links_body.add(target)

    def handle_endtag(self, tag: str) -> None:
        if tag == "title" and self.in_head:
            self.in_title = False
        if tag == "h1" and self.current_h1 is not None:
            value = " ".join(" ".join(self.current_h1).split())
            if value:
                self.h1s.append(value)
            self.current_h1 = None
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                break

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.current_h1 is not None:
            self.current_h1.append(data)


def main(output: str) -> None:
    robots_status, _, _, _, robots_bytes = get(ROBOTS)
    robot_lines = robots_bytes.decode("utf-8", "replace").splitlines()
    rp = urllib.robotparser.RobotFileParser()
    rp.set_url(ROBOTS)
    rp.parse(robot_lines)
    sitemap_status, sitemap_final, _, _, sitemap_bytes = get(SITEMAP)
    if sitemap_status != 200:
        raise SystemExit(f"No se pudo leer sitemap: HTTP {sitemap_status}")
    root = ET.fromstring(sitemap_bytes)
    entries = []
    for url_el in root.findall(".//{*}url"):
        loc_el = url_el.find("{*}loc")
        if loc_el is None or not loc_el.text:
            continue
        lastmod_el = url_el.find("{*}lastmod")
        entries.append({"url": loc_el.text.strip(), "lastmod": lastmod_el.text.strip() if lastmod_el is not None and lastmod_el.text else ""})
    urls = [e["url"] for e in entries]

    def crawl(item: dict[str, str]) -> dict[str, object]:
        url = item["url"]
        row: dict[str, object] = {
            "fecha_corte_utc": datetime.now(timezone.utc).date().isoformat(),
            "url_sitemap": url,
            "lastmod_sitemap": item["lastmod"],
            "http_status": "",
            "url_final": "",
            "redirected": "",
            "content_type": "",
            "title": "",
            "meta_description": "",
            "robots_meta": "",
            "x_robots_tag": "",
            "canonical_count": 0,
            "canonical": "",
            "canonical_status": "",
            "h1_count": 0,
            "h1": "",
            "inlinks_sitemap_all": 0,
            "inlinks_sitemap_body": 0,
            "crawl_note": "",
        }
        if not rp.can_fetch(AGENT, url):
            row["crawl_note"] = "blocked_by_robots"
            return row
        status, final_url, content_type, headers, body = get(url)
        row["http_status"] = status
        row["url_final"] = final_url
        row["redirected"] = "yes" if norm(final_url) != norm(url) else "no"
        row["content_type"] = content_type.split(";")[0]
        row["x_robots_tag"] = headers.get("X-Robots-Tag", headers.get("x-robots-tag", ""))
        if status != 200:
            row["crawl_note"] = "request_error" if status == 0 else "non_200"
            return row
        if "html" not in content_type.lower():
            row["crawl_note"] = "not_html"
            return row
        parser = PageParser(final_url)
        parser.feed(body.decode("utf-8", "replace"))
        title = " ".join("".join(parser.title_parts).split())
        canonicals = parser.canonicals
        row.update({
            "title": title,
            "meta_description": parser.description.strip(),
            "robots_meta": parser.robots.strip(),
            "canonical_count": len(canonicals),
            "canonical": canonicals[0] if canonicals else "",
            "canonical_status": "missing" if not canonicals else "multiple" if len(canonicals) > 1 else "matches_sitemap" if norm(canonicals[0]) == norm(url) else "different_from_sitemap",
            "h1_count": len(parser.h1s),
            "h1": " | ".join(parser.h1s),
            "_links_all": parser.links_all,
            "_links_body": parser.links_body,
            "crawl_note": "",
        })
        return row

    rows: list[dict[str, object]] = []
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as pool:
        futures = {pool.submit(crawl, item): item for item in entries}
        for i, future in enumerate(as_completed(futures), start=1):
            rows.append(future.result())
            if i % 40 == 0 or i == len(entries):
                print(f"Revisadas {i}/{len(entries)} URLs", flush=True)
    rows.sort(key=lambda r: str(r["url_sitemap"]))
    sitemap_set = {norm(u) for u in urls}
    inbound_all: Counter[str] = Counter()
    inbound_body: Counter[str] = Counter()
    for row in rows:
        src = norm(str(row["url_sitemap"]))
        for target in row.pop("_links_all", set()):
            if target in sitemap_set and target != src:
                inbound_all[target] += 1
        for target in row.pop("_links_body", set()):
            if target in sitemap_set and target != src:
                inbound_body[target] += 1
    titles = Counter(str(r["title"]).casefold().strip() for r in rows if r["title"])
    descriptions = Counter(str(r["meta_description"]).casefold().strip() for r in rows if r["meta_description"])
    for row in rows:
        row["inlinks_sitemap_all"] = inbound_all[norm(str(row["url_sitemap"]))]
        row["inlinks_sitemap_body"] = inbound_body[norm(str(row["url_sitemap"]))]
        row["duplicate_title_count"] = titles[str(row["title"]).casefold().strip()] if row["title"] else 0
        row["duplicate_description_count"] = descriptions[str(row["meta_description"]).casefold().strip()] if row["meta_description"] else 0
        row["is_noindex"] = "yes" if "noindex" in (str(row["robots_meta"]) + " " + str(row["x_robots_tag"])).lower() else "no"
        row["h1_status"] = "missing" if not row["h1_count"] else "multiple" if int(row["h1_count"]) > 1 else "one"
    fields = ["fecha_corte_utc", "url_sitemap", "lastmod_sitemap", "http_status", "url_final", "redirected", "content_type", "title", "meta_description", "robots_meta", "x_robots_tag", "is_noindex", "canonical_count", "canonical", "canonical_status", "h1_count", "h1", "h1_status", "duplicate_title_count", "duplicate_description_count", "inlinks_sitemap_all", "inlinks_sitemap_body", "crawl_note"]
    out = Path(output)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    print(f"robots_http={robots_status}; sitemap_http={sitemap_status}; sitemap_final={sitemap_final}; urls={len(rows)}; csv={out}")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default="auditoria-seo-publicado.csv")
    args = parser.parse_args()
    main(args.output)
