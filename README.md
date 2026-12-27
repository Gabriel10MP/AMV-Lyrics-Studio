# AMV Lyrics Studio

A custom Claude Agent Skill for anime AMVs with expressive, music-synchronized lyric typography.

## Skill package

The installable skill is in [amv-lyrics-studio/](amv-lyrics-studio/).

- [Main skill instructions](amv-lyrics-studio/SKILL.md)
- [Typography design reference](amv-lyrics-studio/references/typography-recipes.md)
- [Vocal timing workflow](amv-lyrics-studio/references/timing-workflow.md)
- [ASS lyric layer generator](amv-lyrics-studio/scripts/generate_ass.py)
- [Timing JSON validator](amv-lyrics-studio/scripts/validate_timing.py)

## Purpose

The skill focuses on replacing unrelated generated text in an existing AMV with the user's actual supplied song lyrics, synchronized to the vocals, while preserving the edit's original visual style and effects.

It creates editable timing and typography assets. It does not invent lyrics, automatically recognize sung words, or claim perfect synchronization without checking the audio.

## Installation

For Claude.ai, make a ZIP containing the **contents of the amv-lyrics-studio folder** so that `SKILL.md` is at the ZIP root, then upload it from Claude's Skills customization area.

For Claude Code, copy the `amv-lyrics-studio` folder into `~/.claude/skills/` or the project's `.claude/skills/` directory.

See the package README for script usage and limitations.
