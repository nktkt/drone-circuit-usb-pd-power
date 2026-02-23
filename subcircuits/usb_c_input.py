"""USB-C connector with CC pulldown resistors for sink identification."""

from circuit_synth import Component, Net


def usb_c_input(vbus: Net, gnd: Net, cc1: Net, cc2: Net, dp: Net, dm: Net):
    """USB-C receptacle with 5.1kΩ CC pulldown resistors.

    The 5.1kΩ resistors on CC1/CC2 identify this device as a USB-C sink,
    enabling default USB power (5V) before PD negotiation.
    SHIELD is connected to GND for EMI shielding.
    """
    conn = Component(
        symbol="Connector:USB_C_Receptacle",
        ref="J",
        value="TYPE-C-31-M-12",
        footprint="Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12",
        LCSC="C165948",
    )

    r_cc1 = Component(
        symbol="Device:R",
        ref="R",
        value="5.1k",
        footprint="Resistor_SMD:R_0402_1005Metric",
        LCSC="C25905",
    )

    r_cc2 = Component(
        symbol="Device:R",
        ref="R",
        value="5.1k",
        footprint="Resistor_SMD:R_0402_1005Metric",
        LCSC="C25905",
    )

    # Power pins (multiple pins share same name → PinGroup)
    conn["VBUS"] += vbus
    conn["GND"] += gnd
    conn["SHIELD"] += gnd

    # CC pins for sink identification + PD negotiation
    conn["CC1"] += cc1
    conn["CC2"] += cc2

    # USB 2.0 data
    conn["D+"] += dp
    conn["D-"] += dm

    # CC1 pulldown: 5.1kΩ to GND
    r_cc1[1] += cc1
    r_cc1[2] += gnd

    # CC2 pulldown: 5.1kΩ to GND
    r_cc2[1] += cc2
    r_cc2[2] += gnd
