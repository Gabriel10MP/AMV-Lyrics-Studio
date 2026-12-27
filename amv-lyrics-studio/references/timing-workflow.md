# Vocal timing workflow

## Source of truth

The user's supplied lyric text is authoritative. Never obtain, reconstruct, or guess missing copyrighted lyrics. Ask the user to supply any missing section.

## Timing units

Store all timestamps as seconds (decimal numbers). Use:
- phrase start: first audible onset of the phrase;
- phrase end: end of the sung phrase, allowing a small visual tail when appropriate;
- word start: audible onset of that word;
- word end: end of that word before the next word begins.

Word intervals should be contained inside their parent phrase. A small gap between words is normal. Do not force words to touch if the singer pauses.

## Alignment passes

1. Listen to the full audio once to understand phrasing and structure.
2. Mark phrase boundaries.
3. Replay each phrase and mark word onsets.
4. Check consonant-heavy beginnings and sustained vowels carefully.
5. Review the whole sequence while listening to the song.
6. Correct drift after repeated sections or tempo changes.

## Automatic tools

Automatic speech recognition and forced alignment are only draft aids for sung vocals. They can miss elongated syllables, backing vocals, effects, overlapping voices, and non-English pronunciation. Never present their output as verified without listening.

If audio analysis is unavailable, ask the user for timestamps or provide an explicitly unverified timing draft for review.

## Timing JSON

Minimal phrase-level example:

```json
{
  "resolution": [1080, 1920],
  "events": [
    {"start": 4.20, "end": 5.80, "text": "user supplied phrase"}
  ]
}
```

Word-level example:

```json
{
  "resolution": [1080, 1920],
  "events": [
    {
      "start": 4.20,
      "end": 5.80,
      "text": "user supplied phrase",
      "words": [
        {"start": 4.20, "end": 4.65, "text": "user"},
        {"start": 4.70, "end": 5.80, "text": "supplied phrase"}
      ]
    }
  ]
}
```

The strings above are structural examples only. Replace them with text the user supplied.

## Delivery labels

Clearly label timing as one of:
- **Verified:** checked against the actual audio.
- **Draft:** generated or estimated and awaiting listening review.
- **User-provided:** timestamps supplied by the user and not independently checked.

Never call draft timing verified.
