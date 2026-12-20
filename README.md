# TPT Navis Cyber Defense Architecture

Reference cyber defense, network segmentation, detection engineering, and 72-hour incident response architecture modeled for a multi-terminal maritime container port operating **Navis N4 TOS**.

> **Disclaimer:** Reference architecture and lab portfolio project only; all IP ranges, ACLs, rules, and runbooks are sanitized templates.

## Repository Structure

- `.github/workflows/validate.yml` — CI checks for ACLs, Sigma YAML, Wazuh XML, and Python
- `detection/sigma/` — `SOC-PORT-02..04` Sigma rules
- `detection/zeek/` — Passive network monitor (`SOC-PORT-01`)
- `docs/01-72h-incident-response-runbook.md` — 72h SOC runbook (RACI, escalation, sign-offs)
- `network/firewalls/` — NGFW ACL template and generated configs for Terminals 1–5
- `scripts/generate_terminal_acls.py` — Per-terminal ACL generator
- `siem/wazuh/tpt_navis_rules.xml` — Custom Wazuh rules (`SOC-PORT-01..04`)
- `siem/playbooks/auto_triage_alert.py` — Automated triage playbook
- `simulation/` — Operation Cold Berth drill specs

## Quick Validation

```bash
python3 scripts/generate_terminal_acls.py
python3 -c "import xml.etree.ElementTree as ET; ET.parse('siem/wazuh/tpt_navis_rules.xml'); print('Wazuh XML OK')"
python3 siem/playbooks/auto_triage_alert.py SOC-PORT-01
python3 siem/playbooks/auto_triage_alert.py SOC-PORT-04
