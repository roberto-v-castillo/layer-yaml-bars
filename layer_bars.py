import sys, yaml
quiet = "-q" in sys.argv
path = [a for a in sys.argv[1:] if a != "-q"][0]
with open(path, "r", encoding="utf-8") as fh:
    doc = yaml.safe_load(fh) or {}
layers = doc.get("layers", {})
if not quiet:
    print(f"layers: {len(layers)}")
for name, size in layers.items():
    bar = "#" * max(1, int(size) // 10)
    print(f"{name:12s} {bar} ({size})")