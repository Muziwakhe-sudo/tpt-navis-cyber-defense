# TPT Navis Cyber Defense

Reference cybersecurity architecture, 72-hour incident response runbook, 5-terminal firewall ACLs, Zeek/Sigma detections, and the **Operation Cold Berth** simulation for Transnet Port Terminals (TPT) container terminals running Navis N4.

## Key Design Notes
- **Cell-Based Isolation:** Terminals 1-5 use deterministic `10.<T>.<Z>.0/24` VLAN zones (EDI DMZ, Navis Core, OT/Cranes & Reefers, PAM Bastion, and pull-only WORM Backup Vault) with default-deny east-west blocking.
- **Durban Independence:** Keeps Durban's separate network tenant (`10.99.0.0/16`) isolated from cross-terminal lateral movement.
- **Priority Cargo Continuity:** Protects refrigerated containers and pharmaceutical/medical shipments during containment and clean-room rebuilds.

## Repository Layout
- `docs/01-72h-incident-response-runbook.md` - Printable SOC runbook, RACI matrix, escalation tree, and sign-offs
- `network/firewalls/terminal-ngfw-template.acl` - Source ACL template with `<T>` placeholders
- `network/firewalls/generated/terminal-{1..5}.acl` - Rendered per-terminal firewall policies
- `scripts/generate_terminal_acls.py` - Generator script for Terminals 1-5
- `detection/zeek/tpt_soc_port_01.zeek` - Passive OT/NDR detection for unauthorized Corp IT admin traffic
- `detection/sigma/soc_port_0{2,3,4}_*.yml` - Process, vendor auth, and file-integrity Sigma rules
- `simulation/operation-cold-berth.md` - 4-hour Red/Blue/Purple-Team simulation scenario and criteria

## Validation
```bash
python3 scripts/generate_terminal_acls.py
grep -c '<T>' network/firewalls/generated/terminal-*.acl
python3 -c 'import glob, yaml; [yaml.safe_load(open(p, encoding="utf-8")) for p in glob.glob("detection/sigma/*.yml")]; print("Sigma YAML OK")'
```
