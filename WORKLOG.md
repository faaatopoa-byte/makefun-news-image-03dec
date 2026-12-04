# Worklog: news-image-20261203

All times WIB (UTC+7) unless marked UTC. Work done Friday 4 December
2026, the morning after the news day closed, so the full UTC day of
3 December was available for research.

## Research

- Read the kit RULES (task and judge sections), the standing recipe in
  SUBMISSION-PREP.md, and the build PREP.md before searching.
- Ran a wire pass across regions with web search, then checked dates and
  figures against the source pages. The unverified RESEARCH-PARTIAL.md
  from 3 December was used as a lead list only. Most of its items turned
  out to be 2 December stories and moved to the exclusion list.
- Borderline calls, each resolved by finding the 3 December development
  or dropping the item: Kyiv mall strike (Thursday), WMO El Niño update
  (Thursday), Kim visit conclusion (Thursday, Tianjin), India upper
  house vote (Thursday), Nepal declaration (Thursday), Nigeria audit
  (probe opened Wednesday; Beijing's response reported Thursday), China
  robot rules (draft released Wednesday; public consultation opened
  Thursday and BBC reported it Thursday), US oil reserve (EIA data
  released Wednesday; Reuters market coverage Thursday), Alstom trains
  (DfT confirmed Wednesday; Alstom announced the secured contracts
  Thursday).
- Dropped after checking: Estonia border closure (took effect
  1 December), Senegal boat sinking (1 to 2 December), Botswana elephant
  deaths (November, statement 1 December), Horn of Africa famine warning
  (2 December), UN Lebanon report (1 December), MLB lockout (2 December).

## Build

- Wrote data_03dec.py fresh in the build directory, holding 15 cards,
  21 one-liners, 6 statistics, 7 timeline stamps, and 5 DATE CHECK
  exclusions.
- Pointed build.py at the new data module and set the date line to
  Thursday 3 December 2026.
- First run: AUDIT CLEAN, exit 0. Cards fitted at headline sizes 10 to
  12pt with decks at 8 to 9pt. One-liners rendered at 10pt. DATE CHECK
  rendered at 7pt with 5 items in 5 rows. Footer sources fitted on one
  line at 9pt.
- Determinism: two renders, both 274,405 bytes on the first pass,
  sha256 627bed8b1ca39020db44328ee16cfdfd5923c15096f32ebe255724351e1875a1.

## Visual QA on the final file

Checks ran on entry.png itself: full page, enlarged card 5, enlarged
card 15, map and timeline band, statistics strip, DATE CHECK box, and a
300x300 reduction.

- Defect found: map pins 3 (Kyiv) and 10 (Moscow) touched, and pins 15
  (Geneva) and 3 touched. All digits stayed readable, but the circles
  overlapped.
- Fix: moved pin 10 to 41.5E 56.5N and pin 15 to 4.5E 45.3N, rebuilt,
  and rechecked the map band. All 15 pins are separate and readable.
- No truncated text, no text outside its box, no broken scene art. The
  degree signs and the ñ in El Niño render correctly.
- 300x300 test: date, masthead, six statistics, and card headlines
  readable; map pins visible as red dots.
- Final file after the pin fix: 274,423 bytes, 1024x1024, sha256
  fa4ebc6dfc8d4ac52b440c726eeea95bafa3c282857b253024d87e0fce52c8b7.
  Two renders byte-identical again.

## Entrypoint test

main.py was written from its contract before any earlier edition's
main.py was opened. It validates the PNG signature, IHDR dimensions
(1024x1024), IEND ending, and the 1 MiB cap, copies entry.png to
$MAKEFUN_OUTPUT_DIR or /output, then validates the copy and compares
digests.

Test log:

```
$ cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/mf-out1 python3 .../main.py
wrote /tmp/mf-out1/entry.png sha256 fa4ebc6dfc8d4ac52b440c726eeea95bafa3c282857b253024d87e0fce52c8b7
RUN1_EXIT=0
$ cd / && MAKEFUN_OUTPUT_DIR=/tmp/mf-out2 python3 .../main.py
wrote /tmp/mf-out2/entry.png sha256 fa4ebc6dfc8d4ac52b440c726eeea95bafa3c282857b253024d87e0fce52c8b7
RUN2_EXIT=0
sha256sum entry.png /tmp/mf-out1/entry.png /tmp/mf-out2/entry.png
fa4ebc6d... entry.png
fa4ebc6d... /tmp/mf-out1/entry.png
fa4ebc6d... /tmp/mf-out2/entry.png
cmp: byte-identical OK
```

Local interpreter was Python 3.12.3. The script uses only standard
library modules (hashlib, os, shutil, struct, sys) and no features
beyond Python 3.13.

## Repo staging

Eight files: ENTRY-NOTES.md, LICENSE, README.md, SOURCES.md, WORKLOG.md,
entry.png, main.py, .makefun/owner.json. Every text file was written
fresh in this session. owner.json is 58 bytes with no trailing newline.
entry.png in staging matches the final render digest above.
