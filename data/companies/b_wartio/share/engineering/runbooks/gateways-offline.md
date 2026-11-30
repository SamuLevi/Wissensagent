# Runbook: Many gateways offline

Alert: `GatewaysOfflineSpike` (>5% of gateways offline).

1. Did a **gateway firmware** roll out recently? Staged rollouts can hit a subset (INC-2025-08).
2. Pattern: which board type (`wg200-reva`, `wg200-revb`, `vc3`), which connectivity (Ethernet vs LTE), which
   customers? Rev A boards have **no RTC backup battery** — after a reboot their clock is wrong until time sync
   succeeds, and a wrong clock breaks TLS to the broker ("certificate not yet valid").
3. Check the broker: are TLS handshakes failing? `mosquitto` logs.
4. Time sync: gateways behind strict firewalls may not reach NTP (UDP 123). The agent has an HTTPS `Date`
   fallback since fw 2.3.1; older images on 2.3.0 do not.

Mitigate: pause the firmware rollout; push the fixed firmware; for stuck units, the fallback time source must be
reachable (open outbound 443 to `time.connect.wartio.example`).
