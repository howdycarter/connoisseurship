"""Prepare prompts, blind collected outputs, and tally one review. No model calls."""
import argparse
import hashlib
import json
import random
import sys
from pathlib import Path

EVALS = Path(__file__).resolve().parents[1] / "evals"
ARMS = ("baseline", "guided")
METRICS = ("unsupported_facts", "unnecessary_edits")


def read(path):
    obj = json.loads(path.read_text(encoding="utf-8-sig"))
    if not isinstance(obj, dict):
        raise ValueError(f"Expected a JSON object in {path}")
    return obj


def require_text(record, field):
    if not isinstance(record, dict) or not isinstance(record.get(field), str) or not record[field].strip():
        raise ValueError(f"Supply nonempty text for {field}")


def cases():
    source = read(EVALS / "evals.json")
    trigger = source["trigger_evals"]
    routes = {}
    for name, expected in (("should_trigger", True), ("should_not_trigger", False)):
        for prompt in trigger[name]:
            routes[f"T{len(routes)+1:02}"] = (prompt, expected)
    briefs = read(EVALS / "briefs.json")
    if sorted(b["case"] for b in briefs.values()) != list(range(1, 1 + len(source["output_evals"]))):
        raise ValueError("Each output evaluation needs exactly one brief")
    return briefs, routes


def prepare(briefs, routes):
    """Keep the expected routes and chapter choices out of the prompt packet."""
    return {
        "prompts": {name: brief["prompt"] for name, brief in briefs.items()},
        "route_questions": {key: value[0] for key, value in routes.items()},
    }


def validate(run, briefs, routes):
    require_text(run, "model")
    require_text(run, "conditions")
    pairs, decisions = run.get("pairs", {}), run.get("routes", {})
    if not isinstance(pairs, dict) or not isinstance(decisions, dict) or not (pairs or decisions):
        raise ValueError("Supply one or more pairs or route decisions")
    for name, pair in pairs.items():
        if name not in briefs:
            raise ValueError(f"Unknown brief {name}")
        for arm in ARMS:
            require_text(pair, arm)
        if "chapters" in pair:
            selected = pair["chapters"]
            if not isinstance(selected, list) or not all(isinstance(c, str) for c in selected):
                raise ValueError(f"Expected chapter IDs for {name}")
    for key, answer in decisions.items():
        if key not in routes or not isinstance(answer, bool):
            raise ValueError(f"Expected a known route ID and a boolean, got {key}")
    return pairs, decisions


def blind(pairs, briefs, seed):
    if not pairs:
        raise ValueError("A blind review needs at least one pair")
    # Alternate arms before shuffling so each gets the first slot equally often.
    order = [ARMS[i % 2] for i in range(len(pairs))]
    rng = random.Random(seed)
    rng.shuffle(order)
    if len(order) % 2 and rng.randrange(2):
        order = [ARMS[1 - ARMS.index(arm)] for arm in order]
    key, items = {}, {}
    for name, first in zip((n for n in briefs if n in pairs), order):
        key[name] = {"A": first, "B": ARMS[1 - ARMS.index(first)]}
        items[name] = {
            "prompt": briefs[name]["prompt"],
            **{slot: pairs[name][arm] for slot, arm in key[name].items()},
            "preference": None,
            **{f"{slot}_{metric}": None for metric in METRICS for slot in ("A", "B")},
            "reason": "",
        }
    content = json.dumps([seed, key, items], sort_keys=True).encode("utf-8")
    return {"sheet_id": hashlib.sha256(content).hexdigest(), "items": items}, key


def score_pairs(pairs, briefs, seed, review):
    sheet, key = blind(pairs, briefs, seed)
    if review.get("sheet_id") != sheet["sheet_id"] or not isinstance(review.get("items"), dict):
        raise ValueError("Review does not match these outputs, prompts and seed")
    if set(review["items"]) != set(pairs):
        raise ValueError("Complete exactly the pairs on the review sheet")
    wins = {arm: 0 for arm in (*ARMS, "tie")}
    totals = {arm: dict.fromkeys(METRICS, 0) for arm in ARMS}
    results = {}
    for name, slots in key.items():
        item = review["items"][name]
        require_text(item, "reason")
        if any(item.get(k) != sheet["items"][name][k] for k in ("prompt", "A", "B")):
            raise ValueError(f"Prompt or output changed for {name}")
        if item.get("preference") not in ("A", "B", "tie"):
            raise ValueError(f"Choose A, B or tie for {name}")
        winner = slots.get(item["preference"], "tie")
        wins[winner] += 1
        row = {"preference": winner, "reason": item["reason"]}
        for slot, arm in slots.items():
            row[arm] = {}
            for metric in METRICS:
                value = item.get(f"{slot}_{metric}")
                if type(value) is not int or value < 0:
                    raise ValueError(f"Supply a nonnegative integer for {name}.{slot}_{metric}")
                totals[arm][metric] += value
                row[arm][metric] = value
        results[name] = row
    return {"preferences": wins, "counts": totals, "by_case": results}


def score(run, briefs, routes, seed, review=None):
    pairs, decisions = validate(run, briefs, routes)
    if bool(pairs) != (review is not None):
        raise ValueError("Supply a completed review for paired outputs only")
    missed = [k for k, value in decisions.items() if routes[k][1] and not value]
    extra = [k for k, value in decisions.items() if not routes[k][1] and value]
    chapters = {n: set(p["chapters"]) == set(briefs[n]["chapters"])
                for n, p in pairs.items() if "chapters" in p}
    return {
        "model": run["model"],
        "conditions": run["conditions"],
        "pairs_reviewed": len(pairs),
        "available_briefs": len(briefs),
        "seed": seed if pairs else None,
        "review": score_pairs(pairs, briefs, seed, review) if pairs else None,
        "routing": {
            "assessed": len(decisions), "available": len(routes),
            "correct": len(decisions) - len(missed) - len(extra),
            "missed": missed, "false_activations": extra,
        } if decisions else None,
        "chapter_match": {
            "assessed": len(chapters), "correct": sum(chapters.values()), "by_case": chapters,
        } if chapters else None,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ("prepare", "blind", "score"):
        command = commands.add_parser(name)
        command.add_argument("--out", type=Path, help="Write a new JSON file instead of stdout")
        if name != "prepare":
            command.add_argument("run", type=Path)
            command.add_argument("--seed", type=int, default=0)
        if name == "score":
            command.add_argument("review", nargs="?", type=Path)
    args = parser.parse_args(argv)
    try:
        briefs, routes = cases()
        if args.command == "prepare":
            result = prepare(briefs, routes)
        elif args.command == "blind":
            pairs, _ = validate(read(args.run), briefs, routes)
            result, _ = blind(pairs, briefs, args.seed)
        else:
            result = score(read(args.run), briefs, routes, args.seed,
                           read(args.review) if args.review else None)
        # Escaping non-ASCII on pipes works with legacy Windows code pages.
        text = json.dumps(result, indent=2, ensure_ascii=args.out is None) + "\n"
        if args.out:
            with args.out.open("x", encoding="utf-8", newline="\n") as out:
                out.write(text)
        else:
            sys.stdout.write(text)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
