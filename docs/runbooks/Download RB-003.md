# RB-003 | Router Security Configuration and Audit

**Secure Your SHIoT** | Version 0.1 draft | Parent: PB-002 Network and Device Hardening  
**Status:** Prepared for human and manufacturer-specific technical review. Not operationally validated.  
**Owner:** Authorized router/network owner | **AI contribution:** Documentation drafting and review support, not live configuration.

## 1. Objective and scope
Harden an authorized home or small-business router's administrative plane, firewall, software lifecycle, exposed services, and device access while preserving essential connectivity and safety-related functions. This is a vendor-neutral runbook; exact settings vary by router model, firmware, ISP management, and topology.

## 2. Trigger
Initial router deployment; scheduled quarterly audit; firmware/security advisory; unexpected configuration drift; suspected unauthorized administration; replacement or retirement.

## 3. Authorization and prerequisites
1. Obtain approval from the network owner and identify router model, firmware version, ISP ownership/management constraints, and scope.
2. Confirm an authorized local administrator can regain access after a configuration change. Identify the supported recovery process and a maintenance window.
3. Privately back up the configuration where the vendor supports it. Record baseline firewall, remote administration, DNS, UPnP, WPS, port forwarding, guest isolation, and logging settings. Do not publish credentials, public IPs, configuration exports, or topology.
4. Inventory dependent devices, especially locks, garage controllers, cameras, alarms, HVAC, pool equipment, medical/accessibility devices, and remote-work connectivity.
5. If a compromise is suspected, preserve logs and coordinate with PB-004 before resets or updates that may overwrite evidence.

## 4. Safety and stop conditions
Stop if administrative access is lost, a safety-critical device becomes unavailable, changes conflict with verified vendor guidance, or the router is managed by a provider without authorization. Do not assume disabling a service is harmless; evaluate its dependencies first. Escalate to the owner, ISP, or qualified technician.

## 5. Procedure
| Step | Authorized action | Verification/evidence |
|---|---|---|
| 1 | Identify device, firmware, support status, and whether security updates are available. Follow manufacturer-approved update and recovery instructions. | Firmware version, support source, maintenance record. |
| 2 | Replace default administrative credentials with a unique strong secret; enable MFA for associated cloud administration accounts where supported. Restrict administrative users. | Access review, no secrets recorded. |
| 3 | Review remote administration and cloud management. Disable unneeded access; otherwise use supported secure methods and account safeguards. | Approved access rationale and successful authorized login test. |
| 4 | Verify built-in firewall is enabled and review inbound rules. Remove only unneeded exceptions after dependency checks. | Before/after rule inventory and application tests. |
| 5 | Review port forwards, DMZ exposure, UPnP, and automatic port mapping. Disable unnecessary exposures, documenting legitimate exceptions. | Approved exception list and service verification. |
| 6 | Review DNS configuration for unexpected changes. Validate resolver choice with owner/ISP requirements and record deviations. | Baseline versus reviewed resolver settings. |
| 7 | Review Wi-Fi encryption, WPS, and guest/IoT isolation using RB-002. Avoid duplicating configuration changes across runbooks. | Cross-reference to RB-002 results. |
| 8 | Enable available security/event logging and alerts consistent with device capability and privacy needs. Preserve timestamps and retention limits. | Log availability, alert test if supported. |
| 9 | Verify authorized internet access, DNS resolution, remote work, local device control, alerts, and all safety-critical integrations. | Functional test matrix and owner approval. |
| 10 | Document exceptions, remediation owner, next review date, and final approval. | Completed change record. |

## 6. Verification and acceptance
- [ ] Approved scope, baseline, and recovery method are documented privately.
- [ ] Router firmware/support status is recorded and vendor guidance checked.
- [ ] Administrator access is protected and unnecessary remote access is removed or justified.
- [ ] Firewall rules, port forwards, UPnP, DMZ, DNS, and logging were reviewed.
- [ ] RB-002 wireless controls are referenced without contradictory instructions.
- [ ] Essential connectivity, accessibility, and safety functions pass testing.
- [ ] Exceptions have an accountable owner and review date.

## 7. Rollback and recovery
Stop further changes on loss of connectivity or essential function. Restore only the affected baseline setting through authorized local access, then retest. If unable to recover, use vendor/ISP-supported procedures and qualified support. Factory reset is a last resort requiring explicit owner approval, a reconfiguration plan, and incident-evidence consideration.

## 8. Evidence record (private)
`change_id`, `date`, `router_asset_id`, `vendor_model`, `firmware_version`, `baseline_reference`, `reviewed_controls`, `exceptions`, `dependency_tests`, `rollback_action`, `reviewer`, `approval`, `next_review_date`. Do not include credentials, IP addresses, or exported private configurations in public GitHub.

## 9. AI and automation boundaries
Future Python tooling may check a sanitized manual configuration checklist for missing reviews, undocumented exceptions, and overdue firmware checks. It cannot verify firewall effectiveness or claim live router access without observed evidence. Human authorization and testing are mandatory before changes.

## 10. Source and limitations
Adapted from Bruce Irelan's *Secure Your SHIoT* manuscript, Chapter 3 (Router Security Settings), and PB-002. Manufacturer-specific paths and product behavior must be checked before implementation. This draft is educational and defensive, not proof of deployed security controls.
