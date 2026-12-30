# Prefix Diary

[Open Prefix Diary](https://coolcode.ca/prefixdiary/) to search geographic Canadian NPA–NXX codes and see how their published assignments change over time. Choose 604 or 902, an exchange, a carrier or a status. Select a prefix to inspect its OCN, source assignment date, remarks and observed changes.

<!-- coolcode:guide -->
Paste a Canadian number to check its prefix and any published thousands-block assignment. Browse Halifax and Vancouver exchanges, trace when Canadian area codes split or overlapped, or compare dated Canadian IP registrations.
<!-- /coolcode:guide -->

Paste a formatted phone number, including +1, for a local prefix and thousands-block lookup. [Halifax](https://coolcode.ca/prefixdiary/halifax-phone-prefixes/) and [Vancouver](https://coolcode.ca/prefixdiary/vancouver-phone-prefixes/) open the directory filtered by the exact exchange across area codes. Try Montréal or Halifax, NS. Partial matches can be added with a checkbox. That broader search includes North and West Vancouver for Vancouver, or St-Ferdinand-D’Halifax in Québec for Halifax. The table, CSV and assignment diary use the same search scope. Area codes and saved filters can narrow it further. CNA records describe assignments. Number portability and spoofing limit what they tell you about a caller.

Search 902 and Halifax for telephone assignments. In Canadian IP registrations, compare UBC’s IPv4 block or BCNET’s IPv6 block in the 2016, 2020 and latest ARIN editions, then open its observed routing history.


## Understanding the diary

The first complete national snapshot is the baseline. Later imports compare all eight published attributes by prefix and record both the earlier and later edition dates. A difference happened between two observations. The source assignment date is a separate field. An old assignment can first appear on the day monitoring begins. Same-date corrections can also appear. The diary shows the latest 60 changes matching your filters, with up to 20 more recent changes for a selected prefix. The CSV download includes all current matches. Saved prefixes are stored in this browser.

A prefix identifies a numbering resource. Number portability and the size of exchange areas mean that this data cannot establish a subscriber’s address or current carrier. Special, available and protected codes can lack an exchange or company. Company and pooling information is shown as supplied.

For a thousands-block lookup, the result includes any CNA remarks, including the publisher’s “TBP Testing” label on test records.

## Canadian area code history

[Search the historical timeline](https://coolcode.ca/prefixdiary/area-code-history/) or open the British Columbia and Atlantic Canada editions. Each row links to its page in the [CNA geographic area code history](https://cnac.ca/npa_codes/NPA_History.pdf). The saved CSV contains geographic introductions and boundary extensions from pages 1–8 of the 29 May 2026 edition. Dates retain the source precision. Future plans and dialling-format changes are excluded. For 902, the region column follows the retrospective CNA listing. The 1955 split explicitly includes Newfoundland and Labrador. Original 1947 coverage and the start of customer dialling remain open questions. For context, compare [Bell Telephone Magazine, winter 1947–48, p. 188](https://doc.telephonecollectors.info/dm/47_48_BTM_win_p180_Nationwide_Operator_Toll_Dialing.pdf#page=9) with the [1965 Eastern Newfoundland directory, image 4](https://dai.mun.ca/PDFs/cns_tools/EasternNewfoundlandTelephoneDirectory1965.pdf#page=4). The first map stops short of the island. The later directory describes operator-assisted calls. Neither source dates the start of direct dialling. The three views build offline from the same reviewed file. To update it, compare the numbered pages in a newly dated edition, amend `web/area-code-history/events.csv`, and run the tests and build.

## Canadian IP registrations

[Open the IP directory](https://coolcode.ca/prefixdiary/ip/). Enter an IPv4 address, IPv6 address or aligned CIDR block to compare overlapping registrations in three reports. Try UBC (137.82.0.0), Dalhousie (129.173.0.0) or BCNET (2607:f8f0::). The extracts run in the browser. Following the RDAP link opens the current registration. Following the Route Archaeologist link looks up the address in public BGP observations.

The importer reads ARIN’s extended delegation reports of November 18, 2016 and November 18, 2020 and the latest report. It checks the file and per-family record counts before selecting Canadian IPv4 and IPv6 rows marked allocated or assigned. It preserves whole IPv4 ranges even when a range spans several CIDR blocks. IPv6 values are prefix lengths. The table counts matching records and displays up to ten per edition. The CA code describes the registered organization’s economy. A missing match means no overlapping qualifying Canadian row in that report. Holder names for the three examples come from the linked ARIN RDAP records.

The report date identifies the edition. The registration date can be unknown or can refer to an original registration at another registry. The observed reports do not establish when an intervening classification or range change occurred. Block counts include ranges of different sizes. Device locations and the number of users cannot be derived from them.

[ARIN report description](https://www.arin.net/reference/research/statistics/nro_stats/) · [report archive](https://ftp.arin.net/pub/stats/arin/archive/) · [exchange format](https://www.apnic.net/about-apnic/corporate-documents/documents/resource-guidelines/rir-statistics-exchange-format/).

## Data and maintenance

The [Canadian Numbering Administrator](https://cnac.ca/co_codes/co_code_status.htm) publishes a national [CO Code Status ZIP](https://cnac.ca/data/COCodeStatus_ALL.zip) on weekday nights. The publisher’s date comes from the CSV header record. The separate retrieved date records a successful UTC download. The Tuesday–Saturday GitHub Action follows the expected weekday-night Canadian publications. An older, duplicate-key or incomplete directory is rejected.

Run `python3 scripts/refresh.py` to fetch and compare telephone records and `python3 scripts/refresh_ip.py` for the ARIN extracts. The weekday workflow checks both sources. The IP importer reuses the two validated fixed archives and updates the latest report. Keep the previous `web/records.json.gz` when running it so observed history carries forward. Run `node --test tests/*.test.mjs`, `python3 -m unittest discover -s tests` and `python3 scripts/build.py`. The site works from the committed snapshot and keeps searches in your browser.

<!-- schedule-reliability -->
## Schedule reliability

GitHub Actions schedules refreshes through [refresh.yml](.github/workflows/refresh.yml). GitHub can disable public schedules after 60 days of inactivity. The weekly [schedule guard](.github/workflows/schedule-guard.yml) asks GitHub to keep the listed workflows and the guard itself enabled. It can restore workflows disabled for inactivity, respects manual disables and never collects data.

The [CoolCode VPS watchdog](https://github.com/jsdyer/jsdyer.github.io/tree/main/services/refresh-watchdog) checks the central registry every five minutes. With GitHub App access, it can request an overdue run through GitHub Actions after a grace period. A dispatch alone does not confirm publication. Compare the [run history](https://github.com/jsdyer/prefixdiary/actions) with the [published freshness data](https://coolcode.ca/prefixdiary/status.json).
<!-- /schedule-reliability -->

### Navigation on subpages

Keep the CoolCode tool home link and search on independently opened records
and guides. Pages without the shared layout use `/assets/tool-finder.js` alone,
which adds no visit counter. After editing a template, run
`python3 scripts/build.py` and publish through the existing main branch
workflow. Check a nested page on CoolCode after deployment.
