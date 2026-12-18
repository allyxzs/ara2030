"""CLI for ARA 2030."""
import json, sys
from .core import analyze, chart_svg, demo
from .server import serve

VERSION = "1.0.0"

def _print(title, r):
    print(f"ARA 2030 — Robotaxi Fleet Simulator ({title}, {r['reference_date']})")
    for it in r["items"]:
        print(f"- {it['name']:<28} score {it['score']:6.2f}  {it['status']:<8} {it['detail']}")
    print("metrics: " + " · ".join(f"{k}={v:.2f}" for k, v in r["metrics"].items()))
    for note in r["notes"]:
        print("note: " + note)

def main(argv=None):
    args, raw = [], list(sys.argv[1:] if argv is None else argv)
    i = 0
    while i < len(raw):
        if raw[i] == "--lang" and i + 1 < len(raw):
            i += 2; continue
        args.append(raw[i]); i += 1
    if not args:
        print("usage: ara2030 demo|simulate <file.json>|grafico [path]|serve|--version [--lang en|pt|es]", file=sys.stderr)
        return 2
    try:
        if args[0] in ("--version", "version"):
            print("ara2030 " + VERSION)
        elif args[0] == "demo":
            _print("demo", demo())
        elif args[0] == "simulate":
            with open(args[1], encoding="utf-8") as f:
                print(json.dumps(analyze(json.load(f)), indent=2, ensure_ascii=False))
        elif args[0] == "grafico":
            svg = chart_svg(demo())
            if len(args) >= 2:
                with open(args[1], "w", encoding="utf-8") as f:
                    f.write(svg)
                print("wrote " + args[1])
            else:
                sys.stdout.write(svg)
        elif args[0] == "serve":
            serve()
        else:
            print("usage: ara2030 demo|simulate <file.json>|grafico [path]|serve|--version", file=sys.stderr)
            return 2
    except (ValueError, KeyError, IndexError, OSError) as e:
        print(str(e), file=sys.stderr)
        return 1
    return 0
