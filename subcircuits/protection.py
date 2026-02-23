"""Input protection: PTC fuse + TVS diode."""

from circuit_synth import Component, Net


def input_protection(vbus_in: Net, vbus_out: Net, gnd: Net):
    """Input protection stage between USB-C connector and power rails.

    PTC fuse (3A, 1206): resettable overcurrent protection.
    TVS diode (SMBJ20A, 20V): overvoltage clamping.

    Signal path: VBUS_IN → PTC → VBUS_OUT
    TVS clamps VBUS_OUT to GND.
    """
    # PTC resettable fuse
    ptc = Component(
        symbol="Device:Polyfuse",
        ref="F",
        value="3A",
        footprint="Fuse:Fuse_1206_3216Metric",
        LCSC="C136507",
    )

    # TVS diode (bidirectional)
    tvs = Component(
        symbol="Device:D_TVS",
        ref="D",
        value="SMBJ20A",
        footprint="Diode_SMD:D_SMB",
        LCSC="C112038",
    )

    # PTC fuse: VBUS_IN → VBUS_OUT
    ptc[1] += vbus_in
    ptc[2] += vbus_out

    # TVS diode clamps VBUS_OUT to GND
    tvs[1] += vbus_out
    tvs[2] += gnd
