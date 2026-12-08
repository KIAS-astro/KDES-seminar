# KDES Seminar — notes for Claude

See `README.md` for the full add-meeting workflow, and
`email_templates.md` for speaker invitation / coordination email drafts. Notes below are caveats not
covered there.

## `add_abstracts.py` adds duplicates when re-run

The script does not check whether a `<li>` already has a `<details>` block
following it — it adds one for every `<li><b>...</b>` whose title matches an
abstract. Running it a second time (or running it after a year file already
has abstracts) adds another copy of every matching abstract.

Served files live in `site/`; `build_index.py`, `add_abstracts.py`, `deploy.sh`,
and `meetings_raw.txt` stay at the repo root. `site/index.html` is generated
from the year files by `build_index.py`: edit `site/20XX.html`, never
`index.html`, then rebuild.

When adding a new meeting:
- Edit `meetings_raw.txt` and the year HTML file (`site/20XX.html`) by hand for
  the new entries only.
- If you run `add_abstracts.py`, diff the year file afterward and remove any
  duplicate `<details>` it created on previously-injected entries.
- Safer alternative: paste the `<details>` block manually into `site/20XX.html`
  and skip the script.

## Asking the user for missing info

Before editing, confirm:
- Meeting date (the user often gives a talk without one).
- For each speaker: title, institution. Use `TBD` for an unknown title only
  after the user confirms.
- Watch name order — don't assume Western given/family ordering for
  Chinese/Korean names.
- Speaker pronoun for the announcement email. Do not infer it from the name;
  ask, or drop the pronoun ("X will give a talk titled: ...").

## Announcement drafts stay untracked

Per-meeting announcement drafts live in `drafts/email-draft-NNNth.md` and are
committed along with the meeting.

## Date formats

- Year HTML (`<span class="section">`): `YYYY-MM-DD`
- `meetings_raw.txt` header: `YYYY. M. D at HH:MM  Day / *#ROOM* or Zoom`
- Meeting numbers increment by one; check the most recent block in
  `meetings_raw.txt` for the next number.
