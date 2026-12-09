# Alien Interstellar Data Centers 1–12

Twelve GitHub Pages, deep red and blue alien cyber theme. Each center runs
its own ¥ counter. Together they climb through every number exactly once.

## How the numbers are split (the partition rule)

Block size **B = 10,000,000**. In round r = 0, 1, 2, …, center k (1–12)
owns block number **12r + (k−1)** — the numbers from block × B to
block × B + B − 1. Centers take turns in order. Together the 12 centers
cover every number exactly once: no overlaps, no gaps.

The 10,000,000 figure is the **block size**, not a measured speed.

## How it runs, plainly

- **In the browser:** each center page climbs in the visitor's browser
  while the page is open, ticking from the last shared sync. The pages
  are static files; they cannot run a server process, run while closed,
  send radio signals, or post to Discord.
- **While closed:** a scheduled GitHub Actions workflow runs every
  5 minutes and moves the shared count (`state.json`) forward by
  300,000,000 per center per run — exactly what the on-page display
  tick covers in 5 minutes (1,000,000 per second × 300 seconds), so
  the shared count stays in step with the display. The pages fetch that file on load and continue
  from it. That advance is bookkeeping for the shared count, not a
  measured machine speed.
- **The files** are made by the machine behind the pages, not by the
  pages themselves.
- **Command screen:** `command-screen.html` shows all 12 center pages
  at once, each in its own window on the same screen. Each window runs
  its own counter while the screen is open. It is a plain static page
  with no server and no external dependencies.

## Pages

- Center 1: `alien-dc-1.html` … Center 12: `alien-dc-12.html`
- Monitor: `monitor.html` — fresh/stale per center, combined rate.
  The monitor only reads the shared count; it starts nothing.
- Command screen: `command-screen.html` — all 12 centers at once.

Planned public URLs (not live until published):

- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-1.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-2.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-3.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-4.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-5.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-6.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-7.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-8.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-9.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-10.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-11.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/alien-dc-12.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/monitor.html
- https://alien-servant.github.io/binary-number-rotator/alien-data-centers/command-screen.html

## Discord posting (optional, your secret only)

The workflow posts one short status line to Discord **only** if you add
a repository secret named `DISCORD_WEBHOOK_URL`:

1. On GitHub, open this repository → **Settings → Secrets and
   variables → Actions → New repository secret**.
2. Name: `DISCORD_WEBHOOK_URL`. Value: your Discord channel's webhook
   URL (from Discord: channel settings → Integrations → Webhooks).
   Paste it there only — never send it to anyone in chat, and it is
   never written into any file in this repo.
3. Save. The next scheduled run will post; without the secret the
   workflow skips posting silently and the shared count still advances.

## If the scheduled workflow is not live

The workflow file lives at `.github/workflows/alien-data-centers-advance.yml`.
If it was not pushed with these pages (GitHub's API blocks workflow
files from some push methods), add it by hand in the browser:

1. On GitHub, open this repository → **Add file → Create new file**.
2. Path: `.github/workflows/alien-data-centers-advance.yml`. Paste the
   workflow file contents (same folder, local copy).
3. **Commit changes** directly to `main`. Then **Actions → Advance Alien
   Data Centers → Run workflow** to test it once.

## Local checker

`check-centers.sh` (kept on the builder machine, not published) fetches
the published `state.json` and prints fresh/stale per center.
