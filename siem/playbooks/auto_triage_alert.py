import json
import sys
from datetime import datetime, timezone

AUTOMATED_ACTIONS = {
    "SOC-PORT-01": "DROP session at NGFW + quarantine Corp IT source host via EDR + page SOC Lead.",
    "SOC-PORT-02": "KILL process tree + isolate Navis node at host firewall (preserve DB disk).",
    "SOC-PORT-03": "TERMINATE active PAM tunnel + lock vendor/service account pending verification.",
    "SOC-PORT-04": "TRIGGER WAN kill-switch ACL for affected terminal + snapshot volume + alert DFIR.",
}

def triage(alert: dict) -> dict:
    rule_id = alert.get("rule_id", "UNKNOWN")
    return {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "rule_id": rule_id,
        "terminal": alert.get("terminal", "unknown"),
        "source_ip": alert.get("src_ip", "unknown"),
        "severity": alert.get("severity", "high"),
        "automated_action": AUTOMATED_ACTIONS.get(rule_id, "Escalate to Level 1 SOC Analyst for manual triage."),
    }

if __name__ == "__main__":
    sample = {
        "rule_id": sys.argv[1] if len(sys.argv) > 1 else "SOC-PORT-01",
        "terminal": "T2",
        "src_ip": "172.16.10.45",
        "severity": "critical",
    }
    print(json.dumps(triage(sample), indent=2))
