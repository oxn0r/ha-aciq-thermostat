"""Constants for the ACiQ Thermostat (local) integration."""

from __future__ import annotations

DOMAIN = "aciq_thermostat"
# ACiQ System Card (frontend/aciq-system-card.js), served by the integration
CARD_URL = f"/{DOMAIN}/aciq-system-card.js"
CARD_REGISTERED = f"{DOMAIN}_card_registered"

CONF_ADB_PORT = "adb_port"
CONF_AUTO_DEPLOY = "auto_deploy"
CONF_EXTRA_ALLOWED_IPS = "extra_allowed_ips"
CONF_BLOCK_EGRESS = "block_egress"
CONF_SYNC_CLOCK = "sync_clock"
# Address the thermostat had before DHCP discovery moved the entry (#15): tried again if the new
# address stops answering. Cleared by Reconfigure.
CONF_PREVIOUS_HOST = "previous_host"
# Details of the last address change (#15): where the address was seen and how it was checked
CONF_ADDRESS_CHANGE = "last_address_change"
CONF_DRY_RETURN = "dry_return_previous"
CONF_HIDE_FAN = "hide_fan_speed"          # thermostat entity without fan speed (e.g. kept out of Apple Home)   # after Dry ends in Cool, put back the mode Dry started from

DEFAULT_NAME = "Thermostat"
DEFAULT_PORT = 8080
DEFAULT_ADB_PORT = 5555
DEFAULT_SCAN_INTERVAL = 30

API_HEALTH = "/health"
API_STATE = "/api/state"
API_CONTROL = "/api/control"

# Seconds to wait after a command before re-reading state (long-poll usually
# delivers the change sooner)
REFRESH_DELAY = 1
# After an Auto range write: how long to wait for the thermostat to report the new
# range (dev_app clamps or ignores values without an error)
RANGE_VERIFY_TIMEOUT = 6
# Long-poll: daemon holds GET /api/state?wait= up to this many seconds
LONG_POLL_TIMEOUT = 25
# Retry/backoff ceiling for the long-poll loop and outage re-checks
LONG_POLL_MAX_BACKOFF = 10
# TCP probe timeout used to classify outages
PROBE_TIMEOUT = 3
# Minimum time between automatic redeploys
DEPLOY_MIN_INTERVAL = 60
# How often to confirm the egress rule is still in place (also after every reboot)
EGRESS_VERIFY_INTERVAL = 1800
# Thermostat clock: checked at setup, after reboots/redeploys and this often; corrected
# when off by at least CLOCK_MAX_OFFSET seconds (date has 1 s resolution on the device)
CLOCK_CHECK_INTERVAL = 6 * 3600
# While ADB is unavailable (#14): how often to check whether it's back (a TCP connect)
ADB_RETRY_INTERVAL = 300
# #15: after this long unreachable, try the address the thermostat had before discovery moved it,
# then again at most this often
HOST_FALLBACK_AFTER = 120
HOST_FALLBACK_INTERVAL = 300
CLOCK_MAX_OFFSET = 2.0

# ---- Device / firmware the control frames were verified on (2026-10-19) ----
VERIFIED_FIRMWARE = "tina.tangly.20260314.152301"
VERIFIED_DEV_APP_SHA256 = "63ff55d09f90b0ef896ed5cedccffac50e6a1a4b47efd220e2cb3235ffcabeb3"
# Other builds with the same state lines and command parser (app commands compared in the log, or
# dev_app code fingerprints): control and equipment data (the daemon has each build's g_self_state
# address). firmware -> dev_app sha256
CONTROL_FIRMWARE = {
    "tina.tangly.20260821.063106": "b5a264939ec23c97e9e386cc07b89aca0fd2e91ce49dd91083631a8854f550c4",  # #8
    "tina.tangly.20251105.024132": "18184bc6ba270902881b10b21dfde778e0727a2ef87754c7317a3d729cfdb3fa",  # #12
    # app-command parser largely rewritten (OpenADR added), but the app's commands parse and land the
    # same way (#19's capture), and HA's setpoint, mode, emergency heat and fan commands were tested (#19)
    "tina.tangly.20261126.091248": "c301785ce7cc2f852a8f9edbb96a5e42d35e69a8276f3405b8130567aa3e056c",  # #18, #19
}
# Builds whose state can be read (same status lines; the daemon has the g_self_state address and
# layout) but whose command parser hasn't been compared yet: set up read-only, control stays off.
READ_ONLY_FIRMWARE: dict[str, str] = {}

# Diagnostics: recent dev_app/meiju state and command lines from the thermostat log (no
# msmart lines, which carry network details)
LOG_PATTERN = ("RAC_DEV_AHU3_STATE|parse_tlv|set24V|setTemp|msmart_cmd_ctrl|process_24v_cmd_a3|"
               "kv_parse|page_ui_refresh_background|thermostat_ui_dev_state_response|"
               # Dehumidification switch, screen -> indoor unit (issue #11)
               "humi_ctrl|pack_0xc6_extern|dev_ctrl_dehumidify")
LOG_TAIL_LINES = 1500        # kept after dropping unchanged state lines
LOG_READ_LINES = 20000       # cap on what is read from the thermostat (both log files are ~1 MB)
# State lines the thermostat repeats every second or so: kept only when they change
LOG_STATE_SOURCES = ("RAC_DEV_AHU3_STATE", "process_24v_cmd_a3", "page_ui_refresh_background",
                     "thermostat_ui_dev_state_response")

# Bundled daemon (custom_components/aciq_thermostat/bin/)
DAEMON_FILENAME = "thermostat_api"
DAEMON_DEVICE_PATH = "/tmp/thermostat_api"

# Setpoint limits (device heating_max / cooling_min)
MIN_TEMP = 60
MAX_TEMP = 86
# When the thermostat is set to Celsius (its own heating_max / cooling_min)
MIN_TEMP_C = 16
MAX_TEMP_C = 30
TEMP_STEP = 1

# Daemon "mode" values
DEV_OFF = "off"
DEV_AUTO = "auto"
DEV_COOL = "cool"
DEV_HEAT = "heat"
DEV_FAN_ONLY = "fan_only"
DEV_DRY = "dry"
DEV_EMERGENCY_HEAT = "emergency_heat"

# Fan speed is only adjustable in these modes (the screen/app lock it otherwise)
FAN_ADJUSTABLE_MODES = (DEV_COOL, DEV_HEAT)
FAN_MODES = ["auto", "low", "medium", "high"]

# Dry (dehumidify): communicating systems only. The screen runs a 15/30/45/60 min countdown and
# only starts Dry from Cool; when Dry ends the thermostat is in Cool.
DRY_MINUTES = (15, 30, 45, 60)
SERVICE_START_DRY = "start_dry"
ATTR_DURATION = "duration"

# dev_app auto_state_t (rac_msg.h): what Auto mode is currently doing
AUTO_STATE_NAMES = {0: "none", 1: "cool", 2: "heat", 3: "dry", 4: "fan"}
AUTO_STATE_COOL = 1
AUTO_STATE_HEAT = 2
AUTO_STATE_DRY = 3

# Fallback when auto_state is unknown: indoor coil vs room temperature (degF)
COIL_HEATING_DELTA = 15.0
COIL_COOLING_DELTA = 10.0

# Defrost (#9): in Heat the heat pump reverses to melt the outdoor coil's ice, so the indoor coil
# (normally 90-110 F while heating) turns colder than the outdoor coil, which heats up to 60-80 F.
# Checked on 11 days of a TL04-1's history (2026-11-21): 21 defrosts, from 1-minute ones in mild
# weather (indoor coil only down to ~43 F) to 6-minute ones (~5 F), and no false starts. On when the
# indoor coil is at or below DEFROST_COIL_MAX_F and at least DEFROST_COIL_GAP_F below the outdoor
# coil; off when it reaches DEFROST_END_F or the outdoor coil is colder again (degF).
DEFROST_COIL_MAX_F = 50.0
DEFROST_COIL_GAP_F = 5.0
DEFROST_END_F = 60.0
# Without an outdoor coil reading: indoor coil alone (misses the short, mild-weather defrosts)
DEFROST_ON_F = 40.0
DEFROST_OFF_F = 55.0
# The indoor unit's protect_state while a defrost starts: 2 at the start of every defrost on a
# TL04-1 with a dual-fuel heat pump (2026-11-22..26: 43 defrosts, 44 protection windows, all value 2;
# the extra window was a defrost during a connection gap). It starts 1-3 min before the coils swap,
# so it turns Defrost on earlier and catches short reversals the coil rule misses; the coil rule
# still holds it on until the defrost ends. Not every unit reports it: a MrCool Universal (#9,
# 2026-11-23..28) kept protect_state, four_valve and oil_return at 0 through every defrost, and the
# coil rule alone caught all of them to the second.
DEFROST_PROTECT_STATE = 2

# Auto setpoint type (dev_app temp_zone_control): one setpoint or a heat/cool range
AUTO_SETPOINT_SINGLE = "single"
AUTO_SETPOINT_RANGE = "range"
AUTO_SETPOINT_UNKNOWN = "unknown"

PRESET_NONE = "none"
PRESET_EMERGENCY_HEAT = "emergency_heat"

ISSUE_FIRMWARE = "firmware_unverified"
ISSUE_24V = "conventional_24v"
NEW_ISSUE_URL = "https://github.com/oxn0r/ha-aciq-thermostat/issues/new?template=new_firmware.yml"
BUG_ISSUE_URL = "https://github.com/oxn0r/ha-aciq-thermostat/issues/new?template=bug_report.yml"
ISSUE_24V_READ_ONLY = "read_only_24v"   # pre-1.1.0 test-build note, only deleted now
ISSUE_DEPLOY = "deploy_failed"
ISSUE_ADB = "adb_unavailable"      # ADB stopped answering while the daemon runs (#14)
