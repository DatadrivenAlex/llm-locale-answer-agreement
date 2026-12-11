'Find answer-label disagreements across languages without conflating missing cases with model errors.'

def analyze(data):
    baseline, rows = data["baseline_locale"], data["cases"]
    ids = [row["id"] for row in rows]
    if len(set(ids)) != len(ids):
        raise ValueError("case IDs must be unique")
    result = {}
    for locale in sorted(set(data["locales"]) - {baseline}):
        compared, missing_base, missing_locale, different = [], [], [], []
        for row in rows:
            ident, answers = row["id"], row["answers"]
            a, b = answers.get(baseline), answers.get(locale)
            if a is None:
                missing_base.append(ident)
            if b is None:
                missing_locale.append(ident)
            if a is not None and b is not None:
                compared.append(ident)
                if a != b:
                    different.append(ident)
        result[locale] = {"compared": len(compared), "disagreements": different,
                          "missing_baseline": missing_base, "missing_locale": missing_locale,
                          "agreement": 1 - len(different) / len(compared) if compared else None}
    return result


import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path, help="JSON input file")
    args = parser.parse_args()
    try:
        payload = json.loads(args.input.read_text(encoding="utf-8"))
        print(json.dumps(analyze(payload), indent=2, allow_nan=False))
    except (KeyError, TypeError, ValueError, OSError) as exc:
        parser.exit(2, f"Invalid input: {exc}\n")


if __name__ == "__main__":
    main()
