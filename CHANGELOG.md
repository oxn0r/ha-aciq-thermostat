# Changelog

## 1.5.3 — 2026-12-11
### Added
- **Control is back** on build `tina.tangly.20261126.091248`
  ([#18](https://github.com/oxn0r/ha-aciq-thermostat/issues/18),
  [#19](https://github.com/oxn0r/ha-aciq-thermostat/issues/19)): setpoint, mode, emergency heat (Aux Heat)
  and fan speed. This build rewrote much of its command handling, but the phone app's commands and Home
  Assistant's are processed the same way as on the verified build. Tested from Home Assistant on #19's
  system: setpoint up and back, Cool, Auto, Heat, emergency heat and fan, each confirmed by the thermostat.
  The integration reads every command back on this build and reports any that didn't land.

## 1.5.2 — 2026-12-10
### Added
- Thermostat build `tina.tangly.20261126.091248` (an over-the-air update in December 2026) is supported
  **read-only** ([#18](https://github.com/oxn0r/ha-aciq-thermostat/issues/18),
  [#19](https://github.com/oxn0r/ha-aciq-thermostat/issues/19)): readings and equipment data (outdoor unit,
  coils, compressor, blower, furnace, faults) come back. Control stays off: this build's command handling
  was largely rewritten (it adds utility demand-response support), so it needs its own check first.
- **One download is enough for a new firmware.** While control is off, *Download diagnostics* collects the
  debug report by itself (about 10 seconds longer), so there's no button to press first. It's the same
  read-only report as before, and the file still only goes where you attach it.
### Changed
- The *firmware changed* repair, the new-firmware issue form and the README say to just download
  diagnostics, and to attach the file from a browser (attachments sent by email reply don't arrive).

## 1.5.1 — 2026-12-02
### Fixed
- System card: while the heat pump runs, the indoor coil and supply air are colored against the room
  temperature, so a heat pump turned down low (a 75–80 °F coil) shows as heating instead of neutral gray
  ([#17](https://github.com/oxn0r/ha-aciq-thermostat/issues/17)). Idle and fan only keep the fixed colors.
- System card: on air handlers that report a raw blower speed (MrCool, about 30 to 100+), the blower
  spins faster or slower with it instead of at one fixed speed ([#17](https://github.com/oxn0r/ha-aciq-thermostat/issues/17)).
- README: the Blower stage sensor's raw-speed values on MrCool air handlers.

## 1.5.0 — 2026-11-28
### Added
- **The system card draws your own equipment.** It used to show every system as a heat pump with a gas
  furnace. Now it draws what the thermostat reports: a heat pump or air conditioner outdoors, and indoors
  a coil on a furnace, an air handler (with or without electric heat strips or a boiler's hot-water coil),
  or a boiler heating radiators. Heat strips glow, hot water flows, and two-stage 24 V systems show their
  stage. Thirteen system types are covered, each with every state it can show in the README.
- **System type** sensor (diagnostic): the equipment detected from the thermostat's own settings. On
  communicating systems that is the backup heat setting. On 24 V systems it is the wired terminals and
  the aux heat type. See [docs/SYSTEM-TYPES.md](docs/SYSTEM-TYPES.md).
- Card options `heat_source` and `outdoor_unit` (also in the editor), for systems the thermostat can't tell
  apart, such as a communicating air handler with electric heat strips.
- The card now works on conventional 24 V systems, from the compressor, stage 2, aux heat and fan calls.
- Diagnostics include the detected system and the signals it came from.

### Changed
- The card says *furnace* instead of *gas furnace*, since the thermostat doesn't report the fuel.
- The refrigerant lines run into the indoor coil.
- Indoor units that report a raw blower speed (e.g. 118) instead of a stage show *Blower 118* with a
  medium blower spin.

## 1.4.2 — 2026-11-26
### Changed
- **Defrost now starts from the indoor unit's own defrost signal.**
  - **Before (1.4.0–1.4.1):** Defrost turned on only once the indoor coil was at or below 50 °F and at least
    5 °F colder than the outdoor coil. That happens 1–3 minutes into a defrost, and short defrosts where the
    indoor coil stays above 50 °F were missed.
  - **Now:** while heating with the heat pump, Defrost turns on as soon as the indoor unit reports
    protection state **2**, which it sets as each defrost begins. Once the value clears, the coil rule
    still holds Defrost on until the coils are back to normal, so the end of a defrost works as before.
    Without that value (other units, or no equipment data), the coil rule works exactly as it did.
  - **Only value 2 counts,** and only in Heat (or Auto while heating). Other protection values, and value 2
    in Cool, Off, Fan or Emergency heat, don't turn Defrost on.
  - **Why value 2:** on a dual-fuel TL04-1 (Nov 22–26, 14–61 °F outside), the indoor unit reported 2 at the
    start of all 43 defrosts and at no other time. Based on that testing it looks like the right defrost
    trigger, but it has only been checked on one system so far.
  - Diagnostics and the log now say what started each defrost (`protect_state` or `coil`).
- If Defrost turns on when your system isn't defrosting, or misses a defrost, please
  [open a bug report](https://github.com/oxn0r/ha-aciq-thermostat/issues/new/choose) with a diagnostics
  download taken right after. The Protection sensor's attributes show the value your unit reported.
### Fixed
- The bundled `thermostat_api.sha256` file now matches the bundled service (it was left over from 1.3.1).
  Nothing read it, and the service itself is unchanged.

No change to the service on the thermostat: updating does not restart anything there.

## 1.4.1 — 2026-11-22
### Fixed
- **Fault no longer turns on at every defrost.** The indoor unit sets its protection state for a couple of
  minutes around each defrost's reversal (and likely in other normal limit states; the values aren't mapped
  yet), and Fault counted it as a fault. On one dual-fuel system, Fault turned on 29 times in
  3 weeks of November, always around a heat pump reversal, with no fault code. Fault is now on only for
  fault codes or the indoor unit's fault state, and has them as attributes (`fault_codes`, `fault_state`,
  `protect_state`).
  If an automation used Fault to catch protection states, switch it to the new Protection sensor.
- System card: the Fault chip shows just *Fault* when there's no fault code, instead of *Fault none*.
### Added
- **Protection** diagnostic sensor: on while the indoor unit reports a protection state, with the raw value
  and the last protection's value, start, end and length as attributes.
- Diagnostics: the last 20 protection state changes, with the mode, compressor speed, furnace and coil
  temperatures at the time, to map what each value means. The protection state is also logged at debug
  level and recorded with each defrost.

No change to the service on the thermostat: updating does not restart anything there.

## 1.4.0 — 2026-11-21
### Added
- **Defrost** sensor ([#9](https://github.com/oxn0r/ha-aciq-thermostat/issues/9)): on while the heat pump defrosts.
  While heating with the heat pump, a defrost runs it reversed: the indoor coil (normally 90–110 °F) turns colder
  than the outdoor coil, which heats to 60–80 °F. The sensor turns on when the indoor coil is at or below 50 °F
  and at least 5 °F colder than the outdoor coil, and off when it's back to 60 °F. Checked against 11 days of a
  dual-fuel system's history: all 21 defrosts found, from 1-minute mild-weather ones to 6-minute ones, and no
  false starts. The thermostat shows *Defrosting* as its action, and the system card shows
  *Defrosting* with the refrigerant flow reversed and the outdoor fan stopped. Attributes: the last defrost's
  start, end, length and lowest coil temperature.
- Diagnostics: each defrost is logged with its length and the indoor unit's run bits seen during it, to map the
  bit that marks a defrost.
### Fixed
- **Control keeps working when the thermostat's ADB stops answering**
  ([#14](https://github.com/oxn0r/ha-aciq-thermostat/issues/14)). If ADB (port 5555) doesn't answer but the
  integration's service on the thermostat still does, Home Assistant starts with it instead of retrying forever,
  and a repair notice recommends power-cycling the thermostat. Updates to the service, the cloud block, clock sync
  and debug reports wait until ADB is back; the integration checks every 5 minutes and catches up by itself.
- **The thermostat's address no longer moves away from one that works**
  ([#15](https://github.com/oxn0r/ha-aciq-thermostat/issues/15)). DHCP discovery only changes the stored address
  when the current one stops answering, and keeps the old one. If the new address then stays unreachable for
  2 minutes, the integration tries the previous one and moves back when the same thermostat answers there.
  Reconfigure clears the fallback.
- **Address changes say where they came from** ([#15](https://github.com/oxn0r/ha-aciq-thermostat/issues/15)):
  the log entry gives the DHCP hostname, MAC and IP the thermostat was seen with, the serial check result,
  whether the old address still answered, and whether the address was kept or moved. The last change is shown
  in diagnostics (addresses redacted).

## 1.3.2 — 2026-11-15
### Fixed
- **Aux heat now follows the thermostat's own setting**, for systems with or without backup heat (furnace or heat
  strips) ([#13](https://github.com/oxn0r/ha-aciq-thermostat/issues/13)). Heat started from Home Assistant used to
  always allow aux heat. On heat-pump-only systems the indoor unit then stopped the compressor and ran the blower
  waiting for aux heat that isn't there, and Home Assistant showed the furnace on. Heat now uses the thermostat's
  installer setting, as the screen and the app do. Systems with backup heat get exactly the same command as before.
- **Emergency heat** is only offered (and accepted by the daemon) when the thermostat says backup heat is installed.
### Added
- Daemon: `ui.aux_heat_open` in `/api/state` (the thermostat's aux heat setting; -1 until reported).

## 1.3.1 — 2026-11-13
### Added
- **Build `tina.tangly.20251105.024132` supported** (e.g. AC Pro-branded TL04-1,
  [#12](https://github.com/oxn0r/ha-aciq-thermostat/issues/12)): control (mode, setpoint, Auto range, fan speed,
  Dehumidification) and equipment data. Tested by the reporter. With no app capture on that build, its `dev_app`
  command path was compared with the verified build's code instead: every difference is two 4-byte-smaller
  structs or log line numbers; no command key or check changed.
- Daemon: that build's `g_self_state` address (0x5f340) and layout (308 bytes; members from byte 240 on sit
  4 bytes earlier), behind the same layout check; control enabled on it.
- Debug report: a fingerprint of the thermostat's `dev_app` (per function: size and two hashes with addresses
  masked; per 4-instruction block for ten app-command functions), to compare a new build's command handling with
  the verified one. Only names, sizes and hashes; no code.
- A read-only firmware tier (setup passes, control off) for builds whose state can be read but whose commands
  haven't been compared yet. Empty in this release.
### Fixed
- **Dehumidification** switch is greyed out while control is off, instead of a toggle that gets stuck when pressed.

## 1.3.0 — 2026-11-12
### Added
- **Dehumidification** switch: turns the screen's *Dehumidification* setting on and off from Home Assistant
  (cooling tuned to remove more moisture, separate from Dry). On only in Cool, like the screen; off in any mode.
  Created only on indoor units that report the feature, as soon as the thermostat reports it (no extra restart
  after an update). Unavailable while it can't be turned on (off and not in Cool), so the toggle can't get stuck
  on. Tested on a 20260821 system by the reporter
  ([#11](https://github.com/oxn0r/ha-aciq-thermostat/issues/11)).
- Daemon: `{"dehumidification": true|false}` on `/api/control`, sent as the app's key 0x72 (3 on, 2 off), as seen
  from the Midea app on build 20260821. Refused when the indoor unit doesn't report the feature, or to turn it on
  outside Cool.
### Changed
- Replaces 1.2.2's read-only *Dehumidification* binary sensor, which is removed.

## 1.2.2 — 2026-11-12
### Added
- **Dehumidification** binary sensor: shows the screen's *Dehumidification* switch (cooling tuned to remove more
  moisture, separate from Dry), read-only. Created only on systems whose indoor unit reports the feature
  ([#11](https://github.com/oxn0r/ha-aciq-thermostat/issues/11)).
- Daemon: `dev.humi_ctrl` / `dev.humi_ctrl_fun` in `/api/state`, from the thermostat's indoor-unit state.
### Changed
- The debug report keeps the log lines for the Dehumidification switch, so the command it sends can be mapped.

## 1.2.1 — 2026-10-31
### Added
- Option **Hide fan speed on the thermostat** (off by default): removes fan speed from the climate entity, so it's
  kept off its card and out of Apple Home. The *Fan setting* sensor still shows it. Replaces overriding the entity's
  `supported_features` in customize, which also hid the Auto heat/cool range
  ([#7](https://github.com/oxn0r/ha-aciq-thermostat/issues/7)).
### Changed
- README: don't override `supported_features`, and a Troubleshooting row for missing setpoint handles.

## 1.2.0 — 2026-10-31
### Added
- **ACiQ System Card**, bundled: an animated schematic of the heat pump, refrigerant lines, coil, gas furnace, blower,
  ducts and house. The integration serves it at `/aciq_thermostat/aciq-system-card.js` and loads it in every
  dashboard, so no Lovelace resource or separate HACS frontend repo is needed. A `?v=` query busts the cache on each release.
- README images and GIFs of the card (all four states in one image and one GIF, light and dark), generated from the
  card's code by `tools/card_media`.
- Card picker entry with a visual editor (device, title, optional power and filter sensors) and a default config
  that picks the first ACiQ thermostat.
- The card finds entities through the device's entity registry (by translation key), so it works whatever the device
  is named. The `prefix:` and `entities:` options from the standalone card keep working.
- **Dry (dehumidify)** on communicating systems ([#10](https://github.com/oxn0r/ha-aciq-thermostat/issues/10)): the
  thermostat's Dry Mode, mapped from its screen and tested from the daemon on a TL04-1.
  - **Dry** in the climate entity's modes (it showed as *unknown* before), with *drying* as the action while the
    compressor runs. Like the screen, Dry starts from Cool: from another mode the thermostat is switched to Cool first
    (noted in the logbook).
  - **Dry duration** select (15/30/45/60 min): the thermostat's own setting, shared with the screen.
  - **Dry time left** sensor following the screen's countdown, with an `ends_at` attribute.
  - **`aciq_thermostat.start_dry`** action with an optional duration.
  - Option **After Dry, return to the previous mode** (on): when Dry that Home Assistant started ends in Cool
    (countdown, the 65 °F cut-off, or cancelled), the mode and setpoint it was started from are put back.
  - The system card shows Dry: blue refrigerant flow, water dripping off the coil, and the time left.
  - Daemon: mode 3 = Dry, `dry_minutes` control (msmart key 0x71), the countdown in `ui`; Dry and `dry_minutes` are
    refused on 24 V units.
### Fixed (since the standalone card v0.2.2)
- **Smooth animation:** every sensor update rebuilt the card and restarted its animations from the first frame, and
  the air-duct dashes jumped at each loop. Animations now keep their place across updates, and every loop ends
  where it starts.

## 1.1.3 — 2026-10-29
### Added
- **Equipment data on firmware `tina.tangly.20260821.063106`** (#8): outdoor temperature, indoor and outdoor coil,
  compressor frequency, blower, furnace and fault codes. Its `dev_app` keeps the verified build's state layout at a
  new address (from #8's debug report, taken while heating; values checked against the unit's own readings).
- Defrost groundwork (#9): the **Compressor frequency** sensor's attributes carry the raw indoor-unit bits a defrost
  should flip (reversing valve, outdoor fan, compressor, oil return), on both supported firmware builds, so a defrost
  cycle shows up in history. No defrost sensor yet.
- **Last debug report** diagnostic sensor: the time *Collect debug report* last finished, so the device page confirms
  the press (Home Assistant shows no pop-up for a button). Attributes: pre-flight result, failed checks, whether
  `dev_app` has debug info and whether the state block's layout was found.
### Changed
- README and issue forms say how long the report takes and where its confirmation appears (the sensor and the
  notification bell).

## 1.1.2 — 2026-10-28
### Added
- **Collect debug report** button (replaces *Run pre-flight checks*): runs pre-flight and a read-only deep report
  (firmware and binary hashes, kernel, processes, log window and which functions log, Docker/NAT detection, and from a
  copy of `dev_app` parsed in Home Assistant its symbols, the `g_self_state` layout and a dump of it with the serial
  zeroed). It's added to the next diagnostics download, and a notification links to download it and open an issue.
  No IPs or serial numbers.
- When setup fails pre-flight, the same report is saved to `/config/aciq_thermostat_debug_report_<date>.json`,
  and the error links to a new-firmware issue.
- Repairs notes, the issue forms and the README point to the debug report and the right issue form.
### Removed
- The *Run pre-flight checks* button (its results are in the debug report); the old entity is removed automatically.

## 1.1.1 — 2026-10-28
### Fixed
- **Home Assistant in Docker with bridge networking** ([#8](https://github.com/oxn0r/ha-aciq-thermostat/issues/8)):
  the daemon only allowed the container's own address (e.g. `172.17.0.2`), while the thermostat sees Home
  Assistant's requests from the Docker host's LAN IP, so every request was dropped. The integration now also asks the
  thermostat which address its ADB connection comes from and allows that. The *extra IPs* workaround is no longer
  needed (it does no harm).
### Added
- **Control on firmware `tina.tangly.20260821.063106`** (#8): the phone app's commands on that build go through the
  same command parser with the same keys and fan values, so mode, setpoint, Auto range and fan are enabled. Equipment
  data stays off there (it reads dev_app memory, whose layout differs per build).
- On 24 V units and firmware other than the verified build, every command is checked against what the thermostat
  then reports (`readback` in the command log, plus a warning in the log if it didn't take).

## 1.1.0 — 2026-10-28
Everything from 1.1.0b1–b5 ([#5](https://github.com/oxn0r/ha-aciq-thermostat/issues/5),
[#7](https://github.com/oxn0r/ha-aciq-thermostat/issues/7), [#8](https://github.com/oxn0r/ha-aciq-thermostat/issues/8)),
plus the changes below. Communicating thermostats on the verified firmware behave as in 1.0.7, apart from the Auto range.
### Added
- **Conventional 24 V thermostats** (#5): detected automatically and controlled like communicating ones: mode (Off,
  Heat, Cool, Auto, Fan only, the *Emergency heat* preset), setpoint and Auto low/high, using the app's commands. Each
  command is checked against what the thermostat then reports. Entities for the 24 V outputs and wiring. No fan speed
  (single fan output) and no equipment data. Tested on a heat pump with hydronic aux heat.
- **Auto heat/cool range** (#7) where the thermostat runs Auto with a range.
- **Firmware `tina.tangly.20260821.063106`, read-only** (#8).
- Diagnostics: command log with readback, 24 V state changes (`v24_events`) and `recent_log` (the thermostat's own
  state and command lines, so no ADB capture is needed); serial and IPs redacted.
### Changed (since 1.1.0b5)
- 24 V control is always on: the *24 V thermostats: allow control (test)* option and the *test build* Repairs note are
  removed (a stored option value is ignored).
- `recent_log` keeps every command line and drops state lines that repeat unchanged (ignoring room temperature and
  Wi-Fi signal), so commands aren't crowded out of the thermostat's few-minute log window.

## 1.1.0b5 — 2026-10-28 (pre-release)
### Added
- **24 V mode control, opt-in test** ([#5](https://github.com/oxn0r/ha-aciq-thermostat/issues/5)): the option, now
  *24 V thermostats: allow control (test)*, also allows Off, Heat, Cool, Auto, Fan only and the *Emergency heat*
  preset. The app's capture showed the same mode keys as on communicating units (mode, aux → `cpEmerHeat`, power), so
  the daemon sends the same frames. The integration checks the thermostat reports the new mode (`readback`,
  `reported_mode`). Setpoint control from 1.1.0b4 was confirmed on the reporter's unit.
### Changed
- Daemon: on 24 V units, fan speed is refused (single fan output), and Emergency heat is refused when no aux heat is
  configured (`Aaux=0`).
- `recent_log` in diagnostics leaves out the 24 V room/setpoint line the thermostat logs every second (its values are
  in the state), so it covers much more than the last few minutes.

## 1.1.0b4 — 2026-10-28 (pre-release)
### Added
- **24 V setpoint control, opt-in test** ([#5](https://github.com/oxn0r/ha-aciq-thermostat/issues/5)): with
  *24 V thermostats: allow setpoint changes (test)* on in the options, the setpoint and the Auto low/high can be
  changed from Home Assistant. The app's capture showed it uses the same command keys as on communicating units
  (`TempUnit`/temperature, `0x54`/`0x55`). The integration checks the thermostat reports the new setpoint. Modes and
  fan stay read-only, and the daemon refuses them on 24 V units too.
- **Firmware `tina.tangly.20260821.063106`, read-only** ([#8](https://github.com/oxn0r/ha-aciq-thermostat/issues/8)):
  pre-flight accepts it (with its own `dev_app` hash). Its dev_app logs the same state lines, so mode, setpoints,
  temperature, humidity and compressor state work; equipment data and control stay off until it is verified.
- **Diagnostics include `recent_log`**: the thermostat's last ~1,500 state and command lines (dev_app/meiju only, no
  network lines), read from both log files. Testers make their changes and download diagnostics, with no ADB capture.
### Changed
- Commands on unverified firmware are blocked in Home Assistant with a clear message instead of a daemon error.
- Daemon: on 24 V units, setpoints use the thermostat's own unit and Auto range.

## 1.1.0b3 — 2026-10-27 (pre-release)
Still read-only on 24 V units. From the first equipment runs on [#5](https://github.com/oxn0r/ha-aciq-thermostat/issues/5).
### Fixed
- 24 V: the thermostat's Fan mode (UI mode 5) showed as `unknown`; it's now *Fan only*.
- Diagnostics download: the thermostat serial, its IP and the allowed IPs are redacted, since the download is often
  posted on public issues.
### Changed
- 24 V test plan: added part D (a repeat cooling run, part C, and a phone-app capture for control).

## 1.1.0b2 — 2026-10-27 (pre-release)
Includes 1.1.0b1 (Auto heat/cool range, #7).
### Added
- **Conventional 24 V thermostats, read-only** ([#5](https://github.com/oxn0r/ha-aciq-thermostat/issues/5)), mapped
  from a supervised capture on a Carrier TL04-1. The climate entity shows mode (Off / Auto / Heat / Cool, Aux as
  Heat + *Emergency heat*), setpoint or Auto range, room temperature, and an action from the outputs the thermostat
  drives. New entities: *24 V outputs*, *Compressor call*, *Compressor stage 2 call*, *Aux heat call*, *Fan call*,
  *Reversing valve (O/B)* and *24 V wiring*. Equipment entities that need the communicating bus aren't created on
  24 V units. **Control is disabled**: every command returns an error, and a Repairs note links the
  [test plan](docs/24V-TEST-PLAN.md).
- 24 V state changes are logged at info level and the last 60 are in the diagnostics download (`v24_events`).
- Daemon: `comm_mode` and a raw `v24` block (setpoints, Auto pair, `kv_parse` power/mode/emergency heat, `set24VMode`,
  terminal wiring and outputs), plus the UI's `auto_state`, `fan_state` and setpoint limits. A 24 V unit with no 24 V
  state lines yet still gets a clear Repairs issue instead of a vague retry. Pre-flight names 24 V mode.

## 1.1.0b1 — 2026-10-26 (pre-release)
### Added
- **Auto with a heat/cool range** ([#7](https://github.com/oxn0r/ha-aciq-thermostat/issues/7)). Thermostats whose Auto
  holds separate heat and cool setpoints (dev_app `temp_zone_control: 1`) now get `target_temp_low/high` in Auto, in
  Home Assistant and HomeKit. Before, the card showed one setpoint that snapped back, because the thermostat ignores the
  single setpoint in that mode. Thermostats whose Auto uses one setpoint are unchanged. The integration follows the
  thermostat's setting automatically; Heat and Cool keep one setpoint.
- Range writes use the same command as the app (keys `0x54` cool / `0x55` heat, captured from a user's log and
  verified on a TL04-1). The daemon refuses ranges narrower than the thermostat's deadband, and the integration
  confirms the thermostat reports the new range within a few seconds, with an error showing the values it kept if not.
- Diagnostic sensors: **Auto setpoint type** (one setpoint / heat-cool range), **Auto heat setpoint**, **Auto cool
  setpoint** and **Deadband**.
- Diagnostics download: the last 10 commands with the daemon's reply and range readback, and an `auto_range` summary.
- Logging: each command and the daemon's reply at debug level; rejected commands and unapplied ranges as warnings; a
  log line when the thermostat's Auto setting changes (reload HomeKit Bridge then).
- Daemon: reports `zone_control`, `deadband` and `temp_zone_mode`; Auto range changes wake long-polls.

## 1.0.7 — 2026-10-24
### Fixed
- **Celsius thermostats** ([#4](https://github.com/oxn0r/ha-aciq-thermostat/issues/4)). With the thermostat set to °C
  (on the wall unit or in NetHome Plus) its setpoint is reported in °C, but the integration always assumed °F, so 20 °C
  showed as −7 °C. The daemon now reports the thermostat's unit (`temp_unit`) and the climate entity, its 16–30 °C /
  60–86 °F range and the *Setpoint* sensor follow it; room temperature is converted as needed. Switching the unit on the
  thermostat is picked up within ~1–2 s.
- Setting a temperature on a °C thermostat could switch it back to °F: the setpoint command always carried a unit byte,
  and the firmware changes the display unit when that byte differs. In °C mode the daemon now sends the unit-free
  setpoint command (verified on a TL04-1: applied in °C, unit untouched). Requests may include `"unit": "C"|"F"` and are
  converted to the thermostat's unit.
- After a thermostat reboot in °C mode, the cold-start state read from memory rejected °C setpoints.

## 1.0.6 — 2026-10-20
### Changed
- **Cloud-traffic block self-heals its contents, not just its presence.** The 30-minute check (also after reboots and
  redeploys) now compares the live rule set with the expected one and rebuilds it on any drift: missing, extra or
  reordered lines in `ACIQ_EGRESS` (e.g. a chain built by an older version), a duplicated jump, or a jump that is no
  longer first in `OUTPUT` (where an earlier rule could bypass it). Only our chain and our single jump are managed;
  other rules are never touched. Drift is logged ("had drifted (chain differs; missing 1); rebuilt") and shown as the
  switch's `last_repair` attribute. Verified on a TL04-1: a v1.0.4-built chain was detected and repaired, then
  reported ok.
- Turning the block off removes every jump into the chain (heals duplicates).

## 1.0.5 — 2026-10-20
### Added
- **Thermostat clock kept in sync with Home Assistant** (option, on by default). With its internet blocked the
  thermostat can't use NTP (its DNS for the NTP pool is blocked too), so its clock drifts, and after a reboot it
  starts from a hardware clock that was found ~10 h off. Home Assistant measures the offset over ADB (RTT-compensated)
  at setup, right after any reboot/redeploy and every 6 h, and corrects it with `date -s` when it's ≥ 2 s off.
  Runtime only; never touches the hardware clock or any file; refuses to act if HA's own clock looks unset.
  Verified on a TL04-1: −1.6 s → +0.2 s.
- **Clock offset** diagnostic sensor (attributes: measured offset, last check, last correction).
- *Block cloud traffic* now lets NTP (UDP 123) through, so a router-side NTP intercept (e.g. Firewalla) can answer if
  you allow DNS for the NTP pool.

## 1.0.4 — 2026-10-20
### Fixed
- **Toggling *Block cloud traffic* reloaded the integration** (≈3 s unavailable) and restarted the daemon. The switch
  now applies/removes the rule live over ADB and only persists the option; no reload, daemon untouched. If the
  thermostat can't be reached, the toggle shows an error and the state stays unchanged.
- **Healthy daemon restarted on every reload/restart (v1.0.3).** With long-polling, a waiting child process shares
  the daemon's name, so `pidof` returned two PIDs and the daemon looked "not running". The daemon is now identified
  as the process listening on the API port (matched by PID, robust to BusyBox's truncated names).
- Pre-flight's API-port check failed for the same reason while a long-poll was waiting.
- A custom API port was not passed to the daemon (`-p`); default 8080 unaffected.

### Added
- **Self-healing of extra processes:** stray `thermostat_api` processes that are neither the listening daemon nor its
  long-poll children are removed; if nothing listens, all are cleared and exactly one daemon is started and confirmed.
- **Plain-language deploy reasons** in the log, diagnostics and on the *Daemon started* sensor (attributes
  `last_deploy`, `last_deploy_reason`, `cause`, `thermostat_uptime_at_deploy_s`), e.g. "thermostat rebooted 1m35s ago
  (power loss or restart); daemon reinstalled", "daemon had stopped although the thermostat has been up 2h00m;
  restarted", "upgraded to the bundled daemon build", "restarted with a new allowlist".

### Changed
- Option changes reload only when needed (connection, auto-deploy, extra allowed IPs). *Block cloud traffic* changed
  from the Configure dialog is also applied live.

## 1.0.3 — 2026-10-20
### Added
- **Near-instant updates.** Changes made on the wall unit (setpoint, mode, fan) and equipment state changes reach
  Home Assistant in ~1–2 s instead of up to 30 s. The daemon supports long-polling
  (`GET /api/state?wait=<state_id>&timeout=25`); the integration keeps the 30 s poll as a watchdog and falls back to
  it automatically with an older daemon.
- **Outage diagnosis.** When the API stops answering, quick TCP checks classify it as *network down* (thermostat
  Wi-Fi drop / power loss — no ADB attempt), *daemon gone* (thermostat rebooted — redeploy at once) or *daemon hung*
  (forced restart). One log line per outage with the reason, and the duration on recovery. Recovery re-checks every
  ≤10 s instead of waiting for the next 30 s poll.
- Thermostat uptime recorded at every deploy (log + diagnostics), new diagnostic sensors **Last thermostat boot** and
  **Daemon started**, and an outage/deploy event history in diagnostics.
- Option **Block the thermostat's internet at the source** (off by default): a runtime firewall rule on the
  thermostat drops everything except LAN/Home Assistant traffic, so the ACiQ cloud client's endless DNS retries
  (~40/s with the internet blocked upstream) no longer reach your router. Re-applied after reboots; removed when off.

- **Block cloud traffic** switch on the device page (same as the option), with *rule active*, *dropped packets* and
  *last verified* attributes. Local traffic is never filtered (LAN, all private 10/172.16/192.168 ranges, link-local,
  100.64/10 VPN/Tailscale, Home Assistant, broadcast/multicast). The rule is verified after every reboot/redeploy and
  every 30 min, and re-applied if missing.

### Changed
- Daemon reads the thermostat log incrementally (only new lines, pre-filtered to the two processes it reads) and keeps
  dev_app's memory handle open. Measured on a TL04-1: a state read went from ~0.58 s to ~0.02 s; a waiting long-poll
  costs ~0.85 % of one core (≈ the old 30 s polling average), ~0.15 % with *Block cloud traffic* on.
- With *Block cloud traffic* on, the ACiQ cloud client's CPU use dropped from ~23 % to ~2 % of a core and its outbound
  DNS from ~40/s to 0 (measured), lowering overall thermostat load.
- *Auto state* diagnostic reports *None* outside Auto (the thermostat keeps its last Auto decision while in Heat/Cool;
  climate never used it outside Auto).
- Automatic redeploy back-off 5 min → 1 min; post-command refresh 2 s → 1 s.

### Fixed
- Outage log message had an empty reason (`Daemon unreachable ()`).

## 1.0.2 — 2026-10-20
### Changed
- "Aux heat allowed" moved to the device's diagnostic section (still enabled). It shows backup/furnace heat is
  *permitted* in the current mode (on in Heat), not that the furnace is burning; use the Furnace sensor for that.
### Fixed
- Furnace sensor showed "Normal"/"Hot" (Home Assistant's generic *heat* device class). It now reads **Off** / **Burning**.

## 1.0.1 — 2026-10-20
### Fixed
- **hvac_action showed "cooling" while heating in Auto.** v1.0.0 guessed Auto's direction from room vs setpoint,
  which flips whenever the room drifts across the setpoint inside Auto's deadband. The action now comes from the
  equipment: the thermostat's own Auto state (`auto_state_t`: 1 cool, 2 heat, 3 dry, 4 fan, decoded from the
  firmware and confirmed live), then the indoor coil vs room temperature (≥15 °F above → heating, ≥10 °F below → cooling),
  then the last confirmed direction. Never room vs setpoint. Reported with readings from 2026-10-20 01:14–01:17 UTC.

### Changed
- "Auto state" diagnostic sensor now shows None / Cooling / Heating / Drying / Fan instead of a raw number.

## 1.0.0 — 2026-10-19
First release.
- Config flow with read-only ADB pre-flight checks, **DHCP discovery**, reconfigure and options.
- Self-deploying on-device API daemon (RAM disk only; auto-redeploy after thermostat reboot; atomic swap; checksum-verified).
- Climate entity: Off / Auto / Heat / Cool / Fan only, Emergency heat preset, fan speeds (Heat/Cool), 60–86 °F.
- Equipment sensors: outdoor temperature, indoor/outdoor coil temperatures, compressor frequency and running state,
  **furnace burning**, blower state and stage, fault state and codes.
- Firmware guard with Repairs issue, translated errors, icon translations, diagnostics.
- Cold-start state from `dev_app` memory, so entities are available right after a thermostat reboot.
- Built on [jeffmcfadden/midea-thermostat](https://github.com/jeffmcfadden/midea-thermostat).
