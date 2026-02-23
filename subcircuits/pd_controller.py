"""CH224K USB PD controller for 9V negotiation."""

from circuit_synth import Component, Net


def pd_controller(vbus: Net, gnd: Net, cc1: Net, cc2: Net, dp: Net, dm: Net, pg: Net):
    """CH224K PD controller configured for 9V request.

    CFG pin configuration for 9V:
      CFG1 = GND, CFG2 = Float, CFG3 = Float
    Falls back to 5V if source doesn't support 9V.

    VDD is powered via 510Ω series resistor from VBUS.
    CH224K has an internal shunt regulator that clamps VDD to ~3.3V.
    The resistor limits current: (9V - 3.3V) / 510Ω ≈ 11mA (within 30mA shunt limit).

    PG (Power Good) is active-low open-collector output.
    """
    u = Component(
        symbol="Interface_USB:CH224K",
        ref="U",
        value="CH224K",
        footprint="Package_SO:SSOP-10-1EP_3.9x4.9mm_P1mm_EP2.1x3.3mm",
        LCSC="C970725",
    )

    # VDD supply resistor (510Ω limits current to internal shunt regulator)
    r_vdd = Component(
        symbol="Device:R",
        ref="R",
        value="510",
        footprint="Resistor_SMD:R_0402_1005Metric",
        description="VDD current limiter for internal shunt reg",
    )

    # VDD decoupling (on the VDD side, after the resistor)
    c_vdd = Component(
        symbol="Device:C",
        ref="C",
        value="1uF",
        footprint="Capacitor_SMD:C_0402_1005Metric",
        description="VDD decoupling",
    )

    # PG pull-up resistor (open-collector output)
    r_pg = Component(
        symbol="Device:R",
        ref="R",
        value="10k",
        footprint="Resistor_SMD:R_0402_1005Metric",
    )

    # VDD: VBUS → 510Ω → VDD (internal shunt clamps to 3.3V)
    vdd = Net("VDD_CH224K")
    r_vdd[1] += vbus
    r_vdd[2] += vdd
    u["VDD"] += vdd
    u["GND"] += gnd

    # VBUS sense input (rated up to 13.5V)
    u["VBUS"] += vbus

    # CC lines
    u["CC1"] += cc1
    u["CC2"] += cc2

    # USB data
    u["DP"] += dp
    u["DM"] += dm

    # CFG for 9V: CFG1=GND, CFG2=Float, CFG3=Float
    u["CFG1"] += gnd

    # PG output with pull-up to VDD (3.3V level, safe for downstream logic)
    u["PG"] += pg
    r_pg[1] += vdd
    r_pg[2] += pg

    # VDD decoupling capacitor (close to IC)
    c_vdd[1] += vdd
    c_vdd[2] += gnd
