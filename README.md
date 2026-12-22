# New books for MangaVibe

A [MangaVibe](https://github.com/ivokolarov0/manga-vibe) plugin that shows what turned up in your library.

![The New books page](new_books/shots/feed.webp)

- **A feed by day** ("Today: One Piece, Ch 1101 – Ch 1105") for the series you follow, with a **New for you** row
  on Home and a count in the Sidebar.
- **A message after a scan**, if you like, to ntfy, a Discord webhook or an Apprise API server. Fill in the
  address in **Settings → Plugins → New books**, and try it with **Send a test message**. It can tell about every
  series, or only the ones someone reads.

The last 90 days are kept, in MangaVibe's database. Messages go to the addresses you give and nowhere else.

## Install

It was part of MangaVibe before. **If you had it on, MangaVibe installs it by itself when it updates**, with
your settings and data.

Otherwise, in MangaVibe: **Settings → Plugins → Get more → New books → Install**. Or by hand: copy the
`new_books/` folder from the newest release's source zip into the `plugins` folder of your data folder, then
**Settings → Plugins → Reload plugins**.

A MangaVibe that still has it built in doesn't need this one.

**Updating:** MangaVibe offers a new version in **Settings → Plugins** when one is released.

**To publish a version:** raise `version` in `new_books/__init__.py`, push it, then create a release tagged
`v<version>` (e.g. `gh release create v1.1.0 --generate-notes`).

## Tests

With a MangaVibe checkout next to this repo (`../manga-vibe`, or set `MANGAVIBE_DIR`):

    ..\manga-vibe\.venv\Scripts\python -m pytest        (Windows)
    ../manga-vibe/.venv/bin/python -m pytest              (Linux/macOS)

## Licence

MIT.
