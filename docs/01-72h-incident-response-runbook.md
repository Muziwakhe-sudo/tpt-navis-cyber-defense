# SOC Operational Runbook: Navis TOS Cyber Incident & 72-Hour Recovery
**Document ID:** `TPT-IR-NAVIS-001` | **Classification:** TLP:AMBER (Internal Operations) | **Version:** 1.0
**Scope:** Transnet Port Terminals (TPT) - Container Terminals 1-5 (Navis N4 Core)
**Priority Asset Tier:** Tier-0 (Refrigerated Containers / Pharmaceuticals, Local Gate Systems)

## 1. Incident Metadata & Control Log
- Incident Ticket ID: `INC-` ____________________________
- Detection Date / Time (SAST): `202__ / __ / __` at `__:__`
- Affected Terminal(s): `[ ] T1  [ ] T2  [ ] T3  [ ] T4  [ ] T5  [ ] Durban (Verify Isolated)`
- Primary Attack Vector: `[ ] Vendor VPN/PAM  [ ] Phishing  [ ] EDI/API  [ ] Unknown`
- Incident Commander (IC): ___________________________ / Ext: _____________
- Out-of-Band Bridge: ____________________________________________________

## 2. RACI Governance Matrix
- **WAN Kill-Switch & Isolation:** SOC Lead (R), Infra/OT (R), DFIR (C), CISO/Legal (A), Port Ops & Exec (I)
- **Identity / AD / Vendor VPN Revocation:** SOC Lead (R), Infra/OT (R), DFIR (C), CISO/Legal (A), Port Ops & Exec (I)
- **Offline Reefer & Gate Fallback:** Port Ops Mgr (R/A), Infra/OT (C), SOC/DFIR/CISO/Exec (I)
- **Forensic Acquisition & Scoping:** DFIR (R), SOC/Infra/OT (C), CISO/Legal (A), Port Ops/Exec (I)
- **Clean-Room Rebuild & WORM Restore:** Infra/OT (R), DFIR/Port Ops (C), CISO/Legal (A), SOC/Exec (I)
- **Force Majeure & Customer Notice:** CISO/Legal (R), Exec/CEO (A), DFIR/Port Ops (C), SOC/Infra/OT (I)
- **EDI / Crane Interface Resumption:** Infra/OT (R), Port Ops (R), SOC/DFIR (C), CISO/Legal (A), Exec (I)

## 3. Escalation Tree & Out-of-Band Triggers
- Level 1: SOC Analyst (<= 5 min triage via SOC-PORT-01..06)
- Level 2: On-Call SOC Lead + OT Network Engineer (<= 10 min; trigger WAN kill-switch)
- Level 3: Incident Commander + DFIR Lead + Port Ops Manager (<= 30 min; open Sev-1 bridge)
- Level 4: CISO + General Counsel + Comms (<= 2 hr; regulatory & force majeure assessment)
- Level 5: Executive Committee / CEO (<= 4 hr, or immediately if Durban isolation is threatened)

## 4. Phase-by-Phase Execution & Sign-Off Checklists
### Phase 1: Hours 0-4 - Triage & Emergency Containment
- [ ] P1.1 Confirm trigger alert (`SOC-PORT-01`..`06`) and log SAST timestamp.
- [ ] P1.2 Trip WAN kill-switch ACL isolating affected terminal(s) from corporate IT and peer terminals.
- [ ] P1.3 Verify Durban remains decoupled and clean via read-only telemetry.
- [ ] P1.4 Revoke standing AD admin sessions, vendor VPN/PAM tunnels, and suspect service tokens.
- [ ] P1.5 Freeze non-priority gate-in; deploy offline manifests and reefer power technicians.
- [ ] P1.6 Confirm `VLAN 50` (WORM Backup Vault) is isolated from Zone 2.
- Exit Gate: SOC Lead `__________` SAST `__:__` `[ ] PASS  [ ] HOLD`

### Phase 2: Hours 4-12 - Forensic Preservation & Scoping
- [ ] P2.1 Capture volatile RAM dumps, process lists, and sockets from isolated Navis hosts.
- [ ] P2.2 Image affected disks and preserve DB transaction logs on write-protected storage.
- [ ] P2.3 Audit Navis N4 APIs, EDI queues, and scheduled tasks for web shells or staging archives.
- [ ] P2.4 Identify Patient Zero, initial access timestamp, and compromised account.
- [ ] P2.5 Sandbox-scan candidate `VLAN 50` restore points for zero IOCs.
- [ ] P2.6 Provide preliminary downtime estimate to CISO/Legal.
- Exit Gate: DFIR Lead `__________` SAST `__:__` `[ ] PASS  [ ] HOLD`

### Phase 3: Hours 12-36 - Eradication & Clean-Room Rebuild
- [ ] P3.1 Provision clean-room Zone 2 (`VLAN 20`) staging cell with default-deny outbound rules.
- [ ] P3.2 Deploy Navis app/DB nodes from immutable golden OS images.
- [ ] P3.3 Restore DB records from validated `VLAN 50` WORM snapshot.
- [ ] P3.4 Patch OS/middleware/Navis and install updated EDR/FIM agents before boot.
- [ ] P3.5 Rotate DB passwords, API keys, service accounts, and crane certificates.
- [ ] P3.6 Enforce FIDO2 MFA and session-recorded PAM jump boxes (`VLAN 40`).
- Exit Gate: Infra/OT Lead `__________` SAST `__:__` `[ ] PASS  [ ] HOLD`

### Phase 4: Hours 36-54 - Staged Validation & Priority Cargo Cutover
- [ ] P4.1 Connect rebuilt Navis strictly to local gate systems and reefer yard blocks.
- [ ] P4.2 Reconcile physical yard logs/scanners (Hours 0-36) against restored DB.
- [ ] P4.3 Verify power telemetry and booking accuracy for reefers and medical cargo.
- [ ] P4.4 Issue phased release slots for priority cargo.
- Exit Gate: Port Ops Mgr `__________` SAST `__:__` `[ ] PASS  [ ] HOLD`

### Phase 5: Hours 54-72 - Full Resumption & Hypercare
- [ ] P5.1 Re-enable crane PLC-to-TOS interfaces (`VLAN 30`) one yard block at a time.
- [ ] P5.2 Re-enable external EDI/API feeds (`VLAN 10`) sequentially behind WAF/IPS.
- [ ] P5.3 Maintain 24/7 heightened EDR/SOC watch for 72 hours post-cutover.
- [ ] P5.4 Freeze non-essential changes for 7 days and schedule Post-Incident Review.
- Exit Gate: IC `__________` CISO `__________` Date `202__/__/__`

## 5. Quick-Reference IOC & Evidence Log
| # | Type (IP / Hash / Account / File) | Value | First Seen (SAST) | Action Taken |
| :-: | :--- | :--- | :--- | :--- |
| 1 | | | | |
| 2 | | | | |
| 3 | | | | |
