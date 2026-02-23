"""USB-C PD Power Supply: 5V/3A + 3.3V/1A for drone applications.

Architecture:
  USB-C → PTC Fuse → TVS → VBUS (5-20V, PD negotiated to 9V)
    ├── CH224K PD controller (9V request, 5V fallback)
    ├── TPS54302 Buck → 5V/3A
    │     └── AMS1117-3.3 LDO → 3.3V/1A
    └── Power indicator LEDs
"""

from pathlib import Path

from circuit_synth import Net, circuit

from subcircuits import (
    buck_5v,
    input_protection,
    ldo_3v3,
    pd_controller,
    power_indicators,
    usb_c_input,
)

OUTPUT_DIR = Path(__file__).parent / "output"


@circuit(name="USB_PD_Power_5V3A")
def usb_pd_power():
    """USB-C PD power supply: 9V input → 5V/3A + 3.3V/1A"""

    # ── Power nets ──
    vbus_raw = Net("VBUS_RAW")   # Direct from USB-C connector
    vbus = Net("VBUS")           # After protection (main power bus)
    vcc_5v = Net("VCC_5V")       # 5V regulated output
    vcc_3v3 = Net("VCC_3V3")     # 3.3V regulated output
    gnd = Net("GND")

    # ── Signal nets ──
    cc1 = Net("CC1")
    cc2 = Net("CC2")
    usb_dp = Net("USB_DP")
    usb_dm = Net("USB_DM")
    pg = Net("PG")               # Power Good from CH224K

    # ── Subcircuits ──

    # 1. USB-C connector with CC pulldown resistors (SHIELD → GND internally)
    usb_c_input(vbus_raw, gnd, cc1, cc2, usb_dp, usb_dm)

    # 2. Input protection (PTC fuse + TVS diode)
    input_protection(vbus_raw, vbus, gnd)

    # 3. PD controller (CH224K, requests 9V)
    pd_controller(vbus, gnd, cc1, cc2, usb_dp, usb_dm, pg)

    # 4. 5V/3A buck converter (TPS54302)
    buck_5v(vbus, vcc_5v, gnd)

    # 5. 3.3V/1A LDO (AMS1117-3.3, powered from 5V rail)
    ldo_3v3(vcc_5v, vcc_3v3, gnd)

    # 6. Power indicator LEDs
    power_indicators(vcc_5v, vcc_3v3, gnd)


if __name__ == "__main__":
    ckt = usb_pd_power()

    OUTPUT_DIR.mkdir(exist_ok=True)
    project_name = str(OUTPUT_DIR / "usb_pd_power")

    result = ckt.generate_kicad_project(project_name, generate_pcb=False)

    if result["success"]:
        print(f"KiCad project generated: {result['project_path']}")
        print(f"JSON netlist: {result['json_path']}")
    else:
        print(f"ERROR: {result.get('error', 'Unknown error')}")
        raise SystemExit(1)
