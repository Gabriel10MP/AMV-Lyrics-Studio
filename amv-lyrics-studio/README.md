# AMV Lyrics Studio

A Claude Agent Skill for anime AMVs with expressive, music-synchronized lyric typography.

## What it does

- Preserves an existing edit's style and workflow.
- Uses only lyrics supplied by the user.
- Plans phrase-level and optional word-level vocal timing.
- Designs kinetic typography rather than generic bottom subtitles.
- Generates editable ASS text layers and validates timing JSON.
- Uses Python's standard library; no mandatory third-party Python packages.

## Install

This repository contains the skill in the `amv-lyrics-studio/` folder.

For Claude.ai, package the contents of this folder as a ZIP and upload it in Claude's **Customize > Skills** area (the exact UI label may vary). The ZIP should contain `SKILL.md` at its top level, plus the `references/` and `scripts/` folders.

For Claude Code, copy the `amv-lyrics-studio` folder into your personal `~/.claude/skills/` directory or the project's `.claude/skills/` directory.

## Scripts

Validate a timing file:

```bash
python scripts/validate_timing.py lyrics_timing.json
```

Generate an ASS lyric layer:

```bash
python scripts/generate_ass.py lyrics_timing.json --preset impact
```

Available presets: `impact`, `flow`, `minimal`.

The generated ASS file is an editable text layer, not a rendered video. Open it in a compatible editor/player or import/render it with your video workflow. Check font availability and verify the timing against the actual song.

## Timing data

See the example schema in `SKILL.md` and `references/timing-workflow.md`. Lyrics must be supplied by the user; the skill does not fetch or invent song lyrics.

## Project structure

- `SKILL.md` — main instructions loaded by Claude.
- `references/` — typography and synchronization guidance.
- `scripts/` — lightweight timing validation and ASS generation.

## Limitations

The scripts do not analyze audio, recognize lyrics, or automatically create a finished AMV. They create and validate editable timing assets. Accurate vocal alignment still requires timestamps or listening review.
