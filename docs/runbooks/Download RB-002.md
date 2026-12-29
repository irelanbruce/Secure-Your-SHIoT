# RB-002 | Wireless Network Hardening

**Project:** Secure Your SHIoT  
**Parent playbook:** PB-002 Network and Device Hardening  
**Version:** 0.1 draft | **Status:** Ready for technical review, not production validated  
**Owner:** Authorized network owner | **AI contribution:** Drafting and checklist design only

## 1. Objective and scope
Reduce avoidable wireless-network exposure in an authorized home or small-business environment while preserving device availability, accessibility, and safety. Applies to Wi-Fi access points, router wireless settings, guest/IoT networks, and associated administration accounts. This runbook is vendor-neutral; exact menu paths must be verified against the manufacturer's current documentation before use.

## 2. Trigger
- New router or access-point deployment.
- Quarterly security configuration review.
- New IoT device onboarding or unexpected network access.
- Router firmware advisory, suspected misconfiguration, or configuration drift.

## 3. Prerequisites and approval
1. Confirm written permission from the network owner and identify the exact SSIDs/access points in scope.
2. Inventory devices and note critical dependencies, including locks, cameras, alarms, HVAC, pool controls, medical/accessibility equipment, and remote-work connectivity.
3. Capture a private backup or written baseline of current SSIDs, security modes, access rules, admin access, guest-network configuration, and recovery procedures. Do not record passwords in the runbook or public repository.
4. Schedule a maintenance window, identify an alternate administrative connection, and agree on rollback and owner sign-off.

## 4. Safety and stop conditions
**Stop** if you cannot regain administrative access, if a change disconnects safety-critical devices, if vendor instructions conflict with these generic steps, or if the network is not yours to administer. Restore the approved baseline or obtain qualified support. Never disable essential monitoring or emergency functionality solely to satisfy a checklist.

## 5. Implementation procedure
| Step | Action | Evidence / decision point |
|---|---|---|
| 1 | Review firmware version and vendor support status. Follow verified manufacturer update instructions, preserving a recovery plan. | Firmware version and advisory reference. |
| 2 | Review Wi-Fi security. Prefer WPA3-Personal when all required clients support it; otherwise use supported WPA2-AES or an appropriate compatibility configuration. Avoid obsolete WEP/WPA/TKIP. | Security mode per SSID; compatibility exceptions. |
| 3 | Confirm a strong, unique Wi-Fi passphrase and protected administrator account. Use a password manager; do not place secrets in evidence files. | Owner confirmation, not the secret itself. |
| 4 | Review WPS and disable it if unnecessary and supported. | Before/after setting. |
| 5 | Review router remote administration; disable if not required or protect it using manufacturer-supported secure access. | Approved remote-access rationale. |
| 6 | Review UPnP and exposed services; disable unnecessary functionality after checking application dependencies. | Service inventory and exceptions. |
| 7 | Configure an isolated guest or dedicated IoT network where supported. Confirm required device-to-controller communication still works; a guest SSID does not automatically guarantee isolation. | Segmentation test and compatibility notes. |
| 8 | Confirm router firewall/security defaults and restrict administration to authorized users. | Approved configuration record. |
| 9 | Reconnect representative devices and test internet, local control, alerts, video, access controls, and safety functions. | Functional test results. |
| 10 | Obtain owner approval, record outstanding exceptions, and schedule the next review. | Signed-off change record. |

## 6. Verification checklist
- [ ] Authorized scope and configuration backup recorded privately.
- [ ] WPA3 or compatible WPA2-AES confirmed on each in-scope SSID.
- [ ] Administrator and Wi-Fi credentials reviewed without exposing secrets.
- [ ] WPS, remote management, UPnP, and exposed services assessed.
- [ ] Guest/IoT separation tested, not merely assumed.
- [ ] Required IoT integrations, remote work, and safety features still function.
- [ ] Exceptions, evidence, reviewer, and next review date documented.

## 7. Rollback and recovery
If connectivity, safety, or required automation fails: stop further changes; use the preapproved local administration method; restore the relevant baseline setting one change at a time; retest affected devices; document the deviation. If administrative access is lost, follow the vendor's supported recovery process. A factory reset is a last resort requiring owner approval and consideration of evidence preservation if an incident is suspected.

## 8. Evidence record (private)
`change_id`, `review_date`, `router_asset_id`, `approved_scope`, `baseline_reference`, `settings_reviewed`, `exceptions`, `verification_result`, `rollback_used`, `owner_approval`, `next_review_date`. Do not publish actual SSIDs, MAC/IP identifiers, credentials, or private topology.

## 9. AI and automation opportunities
A future Python checker can validate a **sanitized, manually exported configuration checklist** for missing controls and exceptions. An AI assistant may explain recommendations and suggest verification questions, but cannot claim to have inspected the router or verified settings without supporting evidence. All changes require human authorization.

## 10. Acceptance criteria
- Configuration review and evidence complete for every in-scope SSID.
- Essential services remain operational or an approved rollback is documented.
- All exceptions have an owner and review date.
- No sensitive network details appear in public GitHub files.

## 11. Source and limitations
Adapted from Bruce Irelan's *Secure Your SHIoT* manuscript, Chapter 2 (Wi-Fi Security), and PB-002. This draft deliberately avoids unverified vendor-specific menu instructions. Manufacturer documentation and current security recommendations must be checked before real-world implementation.
