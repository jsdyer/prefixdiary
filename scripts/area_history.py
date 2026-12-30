"""Render the reviewed geographic area-code chronology without a network request."""
import calendar
import csv
from html import escape

SOURCE = "https://cnac.ca/npa_codes/NPA_History.pdf"
REGIONS = {
    "AB": "Alberta", "BC": "British Columbia", "MB": "Manitoba", "NB": "New Brunswick",
    "NL": "Newfoundland and Labrador", "NS": "Nova Scotia", "NT": "Northwest Territories",
    "NU": "Nunavut", "ON": "Ontario", "PE": "Prince Edward Island", "QC": "Québec",
    "SK": "Saskatchewan", "YT": "Yukon",
}
EDITION = "29 May 2026"
VIEWS = [
    ("", "Canadian area code history", set(REGIONS),
     "When did a Canadian area code begin? Follow the original 1947 codes, geographic splits and later overlays through May 2025."),
    ("british-columbia", "British Columbia area code history", {"BC"},
     "604 once served the whole province. Trace the 250 split in 1996, the expansion of 778 in 2007 and the arrival of 257 in 2025."),
    ("atlantic-canada", "Atlantic Canada area code history", {"NB", "NL", "NS", "PE"},
     "Follow the 1955 split from 902 to 506, the arrival of 709 in 1962 and three later overlays."),
]


def format_event(row):
    date = row["date"].split("-")
    when = f"{calendar.month_name[int(date[1])]} {date[0]}" if len(date) == 2 else date[0]
    regions = ", ".join(REGIONS[code] for code in row["region"].split())
    codes = ", ".join(row["related"].split()) or "—"
    return (f'<tr><td><time datetime="{row["date"]}">{when}</time></td>'
            f'<td><strong>{row["code"]}</strong></td><td>{regions}</td><td>{row["change"]}</td>'
            f'<td>{codes}</td><td>{escape(row["detail"])}</td><td><a href="{SOURCE}#page={row["page"]}" '
            f'aria-label="Source page {row["page"]}">p. {row["page"]}</a></td></tr>')


def render_area_history(stage):
    base = stage / "area-code-history"
    with (base / "events.csv").open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    for slug, title, regions, intro in VIEWS:
        selected = [row for row in rows if regions.intersection(row["region"].split())]
        level = "../" if slug else ""
        root = level + "../"
        nav = " · ".join(
            f'<a href="{level or "./"}{other + "/" if other else ""}">{label}</a>'
            for other, label, _, _ in VIEWS if other != slug)
        note = ""
        if "NL" in regions:
            note = (f'<p id="newfoundland"><strong>Was Newfoundland in 902 in 1947?</strong> '
                    f'The <a href="{SOURCE}#page=1">CNA’s retrospective list</a> places Newfoundland and Labrador '
                    'in the 1947 row. It explicitly includes them in the 1955 split to 506. '
                    'The <a href="https://doc.telephonecollectors.info/dm/47_48_BTM_win_p180_Nationwide_Operator_Toll_Dialing.pdf#page=9">'
                    'winter 1947–48 Bell map (p. 188)</a> shows 902, but the map ends before the island of Newfoundland. '
                    'The original extent of 902 remains uncertain.</p>'
                    '<p><strong>Who dialled the code?</strong> The '
                    '<a href="https://dai.mun.ca/PDFs/cns_tools/EasternNewfoundlandTelephoneDirectory1965.pdf#page=4">'
                    '1965 Eastern Newfoundland directory (PDF, image 4)</a> tells callers to give the area code '
                    'to the operator for calls to the mainland. A code on a map cannot date the start of customer dialling.</p>')
        page = f"""<!doctype html><html lang="en-CA"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1"><title>{title} · Prefix Diary</title>
<meta name="description" content="{escape(intro)}"><link rel="canonical" href="https://coolcode.ca/prefixdiary/area-code-history/{slug + '/' if slug else ''}">
<link rel="stylesheet" href="{root}style.css"><script defer src="{level}filter.js"></script><script defer src="/assets/tool-finder.js" referrerpolicy="no-referrer"></script></head><body>
<a class="skip" href="#main">Skip to content</a><header><a href="{root}">Prefix Diary</a><a href="https://coolcode.ca/">CoolCode.ca</a></header>
<main id="main"><div class="hero"><small>Prefix Diary</small><h1>{title}</h1><p>{intro}</p></div>
<section class="panel"><h2>Area codes through time</h2>
<p>A split assigns a new code to part of an existing area. An overlay adds a code across territory that already has one. A boundary extension widens an existing code’s reach.</p>
{note}
<nav aria-label="Other timelines">{nav}</nav>
<div id="filter-tools" class="controls" hidden><label class="search">Find a code, place or change<input type="search" id="filter" placeholder="Try 902, Ontario, or overlay" autocomplete="off"></label></div>
<p id="count" class="summary" role="status">{len(selected)} events in this timeline.</p>
<div class="scroller" role="region" aria-label="Area code events" tabindex="0"><table><thead><tr><th>Introduced or changed</th><th>Area code</th><th>Region in CNA history</th><th>Change</th><th>Related codes</th><th>Local detail</th><th>Source</th></tr></thead>
<tbody>{''.join(format_event(row) for row in selected)}</tbody></table></div></section>
<section class="panel"><h2>Reading the dates</h2><p>The Canadian Numbering Administrator’s {EDITION} edition lists some early events by year alone. This timeline includes historical code assignments and boundary changes from that edition. Proposed relief and changes to dialling rules fall outside its scope.</p>
<p><a href="{SOURCE}">Open the source chronology (PDF)</a> · <a href="{level}events.csv" download>Download the national timeline (CSV)</a></p>
<p><a href="{root}">Look up a Canadian telephone prefix</a> · <a href="https://coolcode.ca/field-notes/reading-a-canadian-phone-prefix/">How to read a Canadian prefix</a> · <a href="https://coolcode.ca/freenet-echo/">Explore early Canadian dial-up networks</a></p></section></main></body></html>"""
        folder = base / slug
        folder.mkdir(exist_ok=True)
        (folder / "index.html").write_text(page, encoding="utf-8")
