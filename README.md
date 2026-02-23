# USB-C PD Power Supply for Drone

Programmatic KiCad circuit design for a USB-C Power Delivery input power supply, generating **5V/3A** and **3.3V/1A** regulated outputs. Built with [circuit-synth](https://github.com/circuit-synth/circuit-synth) (Python → KiCad).

## Architecture

```
USB-C Connector ──→ PTC Fuse (3A) ──→ TVS (SMBJ20A) ──→ VBUS (9V via PD)
  ├── CC1/CC2 (5.1kΩ pulldown)                              │
  └── D+/D- ──→ CH224K (PD negotiation, 9V request)         │
                   ├── VDD: 510Ω → internal 3.3V shunt      │
                   └── PG: Power Good output                 │
                                                             │
                                    TPS54302 Buck ───────→ 5V / 3A
                                         │
                                         └──→ AMS1117-3.3 LDO ──→ 3.3V / 1A
```

## Key Components

| Component | Part | Package | Role |
|-----------|------|---------|------|
| USB-C Connector | TYPE-C-31-M-12 | SMD-16P | Power input |
| PD Controller | CH224K | ESSOP-10 | Negotiates 9V (5V fallback) |
| Buck Converter | TPS54302 | SOT-23-6 | 4.5–28V → 5V/3A sync buck |
| LDO | AMS1117-3.3 | SOT-223 | 5V → 3.3V/1A |
| PTC Fuse | 3A resettable | 1206 | Overcurrent protection |
| TVS Diode | SMBJ20A | SMB | Overvoltage clamping (20V) |

All components are JLCPCB-available with LCSC part numbers specified in the source code.

## Protection

- **Overcurrent**: PTC fuse (input) + TPS54302 built-in OCP + AMS1117 built-in OCP
- **Overvoltage**: SMBJ20A TVS diode on VBUS
- **Short circuit**: TPS54302 hiccup mode + PTC fuse
- **Overtemperature**: TPS54302 and AMS1117 built-in thermal shutdown
- **CH224K VDD**: 510Ω current-limiting resistor protects internal 3.3V shunt regulator at 9V+ VBUS

## Design Parameters

- **CH224K**: CFG1=GND, CFG2/CFG3=Float → 9V PD request
- **TPS54302 FB divider**: 100kΩ / 13.3kΩ → Vout = 0.596V × (1 + 100k/13.3k) ≈ 5.08V
- **Inductor**: 4.7µH, Isat ≥ 3A
- **Input caps**: 22µF/25V × 2
- **Output caps**: 22µF/10V × 2 (5V rail), 22µF × 3 (3.3V rail)

## Project Structure

```
├── pyproject.toml          # Dependencies (circuit-synth >= 0.12.0)
├── main.py                 # Top-level circuit definition + KiCad output
└── subcircuits/
    ├── usb_c_input.py      # USB-C connector + CC pulldown resistors
    ├── pd_controller.py    # CH224K PD negotiation (9V)
    ├── buck_5v.py          # TPS54302 5V/3A buck converter
    ├── ldo_3v3.py          # AMS1117-3.3 3.3V/1A LDO
    ├── protection.py       # Input protection (PTC fuse + TVS)
    └── indicators.py       # Power LED indicators (5V + 3.3V)
```

## Usage

Requires Python 3.12+ and [KiCad 9.0](https://www.kicad.org/) installed.

```bash
# Install dependencies
uv sync

# Generate KiCad project
uv run python main.py

# Output files
ls output/usb_pd_power/
# → .kicad_pro, .kicad_sch, .json, .net
```

Open `output/usb_pd_power/USB_PD_Power_5V3A.kicad_pro` in KiCad to view the schematic.

## Component Count

26 parts total: 3 ICs, 1 connector, 1 fuse, 3 diodes/LEDs, 1 inductor, 8 resistors, 9 capacitors.

## License

MIT
