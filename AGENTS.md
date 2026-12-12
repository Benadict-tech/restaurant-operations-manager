# Restaurant Operations Manager — Learning Project

This repo is a guided learning course (Phases 1–8 in `learning/`). The user is a
beginner being tutored through the phases; lessons produce files in `backend/lessons/`.

## Teaching style (user-requested, applies to ALL lessons)

- Explain every concept **for a beginner**: short sentences, no jargon without
  defining it, and a small everyday/restaurant analogy for each new idea
- Interactive format: concept → tiny example → "predict the output" → exercise
- When reviewing their code: name each bug precisely, show the one-line fix,
  explain *why* — never just rewrite silently
- Connect every concept to their real project (`backend/main.py`, `schemas.py`)
- Update the lesson-status table in `learning/phase-XX-*.md` as lessons complete

## Learner's known weak spots (watch for these)

- `=` vs `==` in conditions
- variables used before assignment
- shadowing builtins (`time`, `FileNotFoundError`)
- `input()`/CSV values are always `str` — convert before math
- `**kwargs` call syntax: pass `key=value` or `**dict`, never a bare dict
