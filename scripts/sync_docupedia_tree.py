#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Lädt eine Docupedia-Hauptseite (per Shortlink z.B. W4J7w oder OwOLdgE) inklusive
aller Unterseiten (Child Pages) herunter und speichert sie als Markdown für Dora.

Voraussetzung:
  pip install requests markdownify
  Umgebungsvariable CONFLUENCE_TOKEN (Personal Access Token aus Docupedia)
"""

import os
import re
import sys
import argparse
import requests
from markdownify import markdownify as md

BASE_URL = "https://inside-docupedia.bosch.com/confluence"
PAT_TOKEN = os.getenv("CONFLUENCE_TOKEN", "")

# Falls du innerhalb des Bosch-Netzwerks keinen Proxy für interne .bosch.com Domains brauchst:
SESSION = requests.Session()
SESSION.trust_env = False
if PAT_TOKEN:
    SESSION.headers.update({
        "Authorization": f"Bearer {PAT_TOKEN}",
        "Accept": "application/json"
    })


def resolve_shortlink_to_page_id(shortlink: str) -> str:
    """Löst einen Confluence-Shortlink (/x/W4J7w) in die numerische Page-ID auf."""
    url = f"{BASE_URL}/x/{shortlink}"
    resp = SESSION.get(url, allow_redirects=True, timeout=30)
    resp.raise_for_status()

    # Fall 1: pageId steht direkt in der Ziel-URL (?pageId=123456)
    match = re.search(r"pageId=(\d+)", resp.url)
    if match:
        return match.group(1)

    # Fall 2: URL hat Format /pages/2276708979/...
    match_path = re.search(r"/pages/(\d+)", resp.url)
    if match_path:
        return match_path.group(1)

    # Fall 3: Aus dem HTML-Meta-Tag ajs-page-id auslesen
    match_meta = re.search(r'name="ajs-page-id"\s+content="(\d+)"', resp.text)
    if match_meta:
        return match_meta.group(1)

    raise ValueError(f"Konnte keine Page-ID für Shortlink '{shortlink}' ermitteln (Ziel-URL: {resp.url})")


def fetch_page_and_descendants(root_page_id: str, limit: int = 50) -> list:
    """Lädt die Hauptseite und alle darunterliegenden Unterseiten per CQL."""
    pages = []

    # 1. Hauptseite abrufen
    root_url = f"{BASE_URL}/rest/api/content/{root_page_id}?expand=body.storage,version,ancestors"
    root_resp = SESSION.get(root_url, timeout=30)
    root_resp.raise_for_status()
    pages.append(root_resp.json())

    # 2. Alle Unterseiten (Descendants) über CQL abrufen
    start = 0
    while True:
        cql_url = (
            f"{BASE_URL}/rest/api/content/search"
            f"?cql=ancestor={root_page_id}%20AND%20type=page"
            f"&expand=body.storage,version,ancestors"
            f"&limit={limit}&start={start}"
        )
        resp = SESSION.get(cql_url, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        results = data.get("results", [])
        pages.extend(results)

        if len(results) < limit:
            break
        start += limit

    return pages


def pages_to_markdown(pages: list) -> str:
    """Konvertiert eine Liste von Confluence-Seiten in ein strukturiertes Markdown-Dokument."""
    md_blocks = []
    for page in pages:
        title = page.get("title", "Unbekannter Titel")
        page_id = page.get("id", "")
        webui = page.get("_links", {}).get("webui", "")
        full_url = f"{BASE_URL}{webui}" if webui else ""
        ancestors = [a.get("title", "") for a in page.get("ancestors", [])]
        breadcrumb = " > ".join(ancestors + [title]) if ancestors else title

        html_body = page.get("body", {}).get("storage", {}).get("value", "")
        clean_md = md(html_body, heading_style="ATX").strip()

        block = (
            f"## {title}\n\n"
            f"- **Docupedia Page ID:** `{page_id}`\n"
            f"- **Pfad:** {breadcrumb}\n"
            f"- **Link:** {full_url}\n\n"
            f"{clean_md}\n\n---\n"
        )
        md_blocks.append(block)

    return "\n".join(md_blocks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Docupedia Seitenbaum nach Markdown exportieren")
    parser.add_argument("--shortlink", required=True, help="Confluence Shortlink-Code, z.B. W4J7w oder OwOLdgE")
    parser.add_argument("--output", required=False, help="Optionaler Dateipfad zum Speichern in references/")
    args = parser.parse_args()

    if not PAT_TOKEN:
        print("FEHLER: Bitte setze zuerst die Umgebungsvariable CONFLUENCE_TOKEN.", file=sys.stderr)
        sys.exit(1)

    page_id = resolve_shortlink_to_page_id(args.shortlink)
    all_pages = fetch_page_and_descendants(page_id)
    markdown_result = pages_to_markdown(all_pages)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(markdown_result)
        print(f"Erfolgreich {len(all_pages)} Seiten nach {args.output} exportiert.")
    else:
        print(markdown_result)
