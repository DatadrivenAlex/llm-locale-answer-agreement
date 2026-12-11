# LLM Locale Answer Agreement

Find answer-label disagreements across languages without conflating missing cases with model errors.

Input: `baseline_locale`, `locales`, and `cases`, a list of objects with unique `id` and an `answers` mapping from locale to canonical label. For each locale, reports disagreement only on the intersection of answered cases; missing baseline and locale cases are reported separately. An explicit label such as `abstain` is an answer, whereas an omitted or null label is missing. Agreement is not accuracy. This offline demo does not translate or invoke a model.

## Run locally

Python 3.11+; no third-party dependencies.

```sh
python demo.py example.json
python -m unittest discover -v
```

`example.json` contains synthetic input for the demo.
