"""Power indicator LEDs for 5V and 3.3V rails."""

from circuit_synth import Component, Net


def power_indicators(vcc_5v: Net, vcc_3v3: Net, gnd: Net):
    """LED indicators for power rails.

    5V rail: Green LED with 1kΩ resistor (~3mA)
    3.3V rail: Green LED with 680Ω resistor (~3mA)
    """
    # 5V indicator
    led_5v = Component(
        symbol="Device:LED",
        ref="D",
        value="Green",
        footprint="LED_SMD:LED_0603_1608Metric",
        description="5V power indicator",
    )
    r_led_5v = Component(
        symbol="Device:R",
        ref="R",
        value="1k",
        footprint="Resistor_SMD:R_0402_1005Metric",
        description="5V LED current limiter",
    )

    # 3.3V indicator
    led_3v3 = Component(
        symbol="Device:LED",
        ref="D",
        value="Green",
        footprint="LED_SMD:LED_0603_1608Metric",
        description="3.3V power indicator",
    )
    r_led_3v3 = Component(
        symbol="Device:R",
        ref="R",
        value="680",
        footprint="Resistor_SMD:R_0402_1005Metric",
        description="3.3V LED current limiter",
    )

    # 5V LED: VCC_5V → R → LED(A→K) → GND
    r_led_5v[1] += vcc_5v
    r_led_5v[2] += led_5v[2]    # Resistor to anode (pin 2 = A)
    led_5v[1] += gnd             # Cathode (pin 1 = K) to GND

    # 3.3V LED: VCC_3V3 → R → LED(A→K) → GND
    r_led_3v3[1] += vcc_3v3
    r_led_3v3[2] += led_3v3[2]  # Resistor to anode (pin 2 = A)
    led_3v3[1] += gnd            # Cathode (pin 1 = K) to GND
