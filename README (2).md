# Publisher Dedupe Script

A small script written for the SpendOptix take-home (Task 1 bonus). It flags rows in the cleaned inventory CSV that likely belong to the same publisher, so a planner doesn't double-count reach across them — for example, counting `ndtv.com`, `ndtv.in`, and `NDTV` (app) as three separate audiences when they're really one.

## What it does

1. Reads `cleaned_inventory.csv`.
2. Takes each row's `site_or_app` name and normalizes it: lowercases it, strips common suffixes (`.com`, `.in`, `.info`), drops noise words (`app`, `website`, `short news app`), and removes all spaces and punctuation.
3. Groups rows that end up with the same normalized string.
4. Prints every group that has more than one row in it.

## How to run it

```bash
python3 dedupe.py
```

No external libraries — just the Python standard library (`csv`, `re`). Works with Python 3.6+.

## Example output

```
Possible duplicate publishers found:

- JioHotstar, JioHotstar
- ndtv.com, ndtv.in, NDTV
- Way2News, Way2News - Short News App
```

## Features

- Zero setup: no API keys, no installs, no network calls.
- Runs in well under a second on a file this size.
- Easy to audit: the whole matching rule is one `normalize()` function, about 5 lines.
- Safe by default: it only *reports* possible duplicates, it never merges rows or changes reach numbers itself — a human still decides what to do with each group (which is what the take-home's own write-up does: "grouped, not merged").

## Where it fails / known limitations

- **Only matches on name text.** It cannot catch publishers that are owned by the same company but have completely different names — for example `bhaskar.com` and `Dainik Bhaskar`, or `facebook.com` and `whatsapp.com` (both Meta). Those require outside knowledge (who owns what), not string comparison, and this script has none of that.
- **No fuzzy matching.** It only groups *exact* matches after normalization. A typo or a slightly different naming convention (e.g. "Way2 News" with a space, or "NDTV India") would not be caught.
- **Normalization rules are hand-picked**, not learned — the list of suffixes and noise words to strip (`.com`, `app`, etc.) was chosen by looking at this specific dataset. A different inventory export with different naming conventions (e.g. Hindi-script names, different TLDs) might need the rule list extended.
- **No confidence score.** Every group it finds is presented the same way, whether it's an obvious match (two identical strings) or a looser one — there's no ranking of how sure the match is.
- **Doesn't use `publisher_id`.** The cleaned CSV already has a `publisher_id` column that was assigned manually during this take-home; the script works independently of that column (it's meant to show how such groupings could be found programmatically, not to replace the manual review).

## Possible next steps

- Add a lookup table or small knowledge base of parent-company ownership (e.g. "DB Corp owns bhaskar.com and Dainik Bhaskar") to catch cross-brand duplicates.
- Add fuzzy string matching (e.g. Levenshtein distance) to catch near-misses like typos or spacing differences.
- Cross-check groups against `publisher_id` to see where the script's automatic grouping agrees or disagrees with the manual tagging.
