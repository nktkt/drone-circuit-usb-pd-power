"""AMS1117-3.3 LDO regulator for 3.3V/1A output."""

from circuit_synth import Component, Net


def ldo_3v3(vin_5v: Net, vout_3v3: Net, gnd: Net):
    """AMS1117-3.3 LDO: 5V input → 3.3V/1A output.

    Input from the 5V buck output rail for better efficiency
    (1.7V dropout vs 5.7V+ from VBUS).

    Components:
    - Input capacitor: 22µF
    - Output capacitors: 22µF × 2
    """
    u = Component(
        symbol="Regulator_Linear:AMS1117-3.3",
        ref="U",
        value="AMS1117-3.3",
        footprint="Package_TO_SOT_SMD:SOT-223-3_TabPin2",
        LCSC="C6186",
    )

    # Input capacitor
    c_in = Component(
        symbol="Device:C",
        ref="C",
        value="22uF",
        footprint="Capacitor_SMD:C_0805_2012Metric",
        description="LDO input cap",
    )

    # Output capacitors (22µF × 2 for stability)
    c_out1 = Component(
        symbol="Device:C",
        ref="C",
        value="22uF",
        footprint="Capacitor_SMD:C_0805_2012Metric",
        description="LDO output cap",
    )
    c_out2 = Component(
        symbol="Device:C",
        ref="C",
        value="22uF",
        footprint="Capacitor_SMD:C_0805_2012Metric",
        description="LDO output cap",
    )

    # AMS1117 connections
    u["VI"] += vin_5v
    u["VO"] += vout_3v3
    u["GND"] += gnd

    # Input capacitor
    c_in[1] += vin_5v
    c_in[2] += gnd

    # Output capacitors
    c_out1[1] += vout_3v3
    c_out1[2] += gnd
    c_out2[1] += vout_3v3
    c_out2[2] += gnd
