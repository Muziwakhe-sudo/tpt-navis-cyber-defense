from pathlib import Path

root = Path(__file__).resolve().parent.parent
template = (root / "network/firewalls/terminal-ngfw-template.acl").read_text(encoding="utf-8")
out_dir = root / "network/firewalls/generated"
out_dir.mkdir(parents=True, exist_ok=True)

for terminal in range(1, 6):
    rendered = template.replace("<T>", str(terminal))
    (out_dir / f"terminal-{terminal}.acl").write_text(rendered, encoding="utf-8")

print("Generated ACLs for Terminals 1-5.")
