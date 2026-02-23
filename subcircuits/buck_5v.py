"""TPS54302 synchronous buck converter for 5V/3A output."""

from circuit_synth import Component, Net


def buck_5v(vin: Net, vout_5v: Net, gnd: Net):
    """TPS54302 buck converter: 4.5-28V input → 5V/3A output.

    Feedback divider: R_upper=100kΩ, R_lower=13.3kΩ
    Vout = 0.596V × (1 + 100k/13.3k) = 5.08V

    Components:
    - Boot capacitor: 100nF
    - Input capacitors: 22µF/25V × 2
    - Output capacitors: 22µF/10V × 2
    - Inductor: 4.7µH (Isat ≥ 3A)
    """
    u = Component(
        symbol="Regulator_Switching:TPS54302",
        ref="U",
        value="TPS54302",
        footprint="Package_TO_SOT_SMD:SOT-23-6",
        LCSC="C311983",
    )

    # Feedback divider
    r_upper = Component(
        symbol="Device:R",
        ref="R",
        value="100k",
        footprint="Resistor_SMD:R_0402_1005Metric",
        description="FB upper divider",
    )
    r_lower = Component(
        symbol="Device:R",
        ref="R",
        value="13.3k",
        footprint="Resistor_SMD:R_0402_1005Metric",
        description="FB lower divider",
    )

    # Boot capacitor
    c_boot = Component(
        symbol="Device:C",
        ref="C",
        value="100nF",
        footprint="Capacitor_SMD:C_0402_1005Metric",
        description="Boot capacitor",
    )

    # Input capacitors (22µF/25V × 2)
    c_in1 = Component(
        symbol="Device:C",
        ref="C",
        value="22uF/25V",
        footprint="Capacitor_SMD:C_0805_2012Metric",
        LCSC="C45783",
        description="Input bulk cap",
    )
    c_in2 = Component(
        symbol="Device:C",
        ref="C",
        value="22uF/25V",
        footprint="Capacitor_SMD:C_0805_2012Metric",
        LCSC="C45783",
        description="Input bulk cap",
    )

    # Output capacitors (22µF/10V × 2)
    c_out1 = Component(
        symbol="Device:C",
        ref="C",
        value="22uF/10V",
        footprint="Capacitor_SMD:C_0805_2012Metric",
        description="Output cap",
    )
    c_out2 = Component(
        symbol="Device:C",
        ref="C",
        value="22uF/10V",
        footprint="Capacitor_SMD:C_0805_2012Metric",
        description="Output cap",
    )

    # Power inductor
    inductor = Component(
        symbol="Device:L",
        ref="L",
        value="4.7uH",
        footprint="Inductor_SMD:L_Abracon_ASPI-4030S",
        LCSC="C408412",
        description="4.7uH power inductor, Isat>=3A",
    )

    # Internal net for switch node
    sw = Net("SW")

    # Internal net for feedback
    fb = Net("FB_5V")

    # TPS54302 connections
    u["VIN"] += vin
    u["GND"] += gnd
    u["EN"] += vin           # EN tied to VIN (always enabled)
    u["SW"] += sw
    u["FB"] += fb
    boot = Net("BOOT")
    u["BOOT"] += boot

    # Boot capacitor: BOOT to SW
    c_boot[1] += boot
    c_boot[2] += sw

    # Input capacitors
    c_in1[1] += vin
    c_in1[2] += gnd
    c_in2[1] += vin
    c_in2[2] += gnd

    # Inductor: SW → VOUT
    inductor[1] += sw
    inductor[2] += vout_5v

    # Output capacitors
    c_out1[1] += vout_5v
    c_out1[2] += gnd
    c_out2[1] += vout_5v
    c_out2[2] += gnd

    # Feedback divider: VOUT → R_upper → FB → R_lower → GND
    r_upper[1] += vout_5v
    r_upper[2] += fb
    r_lower[1] += fb
    r_lower[2] += gnd
