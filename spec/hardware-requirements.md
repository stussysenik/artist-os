# Artist-OS Hardware Requirements

## Revision History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2025-01 | Initial | Draft requirements |

---

## Target Device Categories

### Category A: Daily Driver (Primary)

The main device for daily use. Must be self-sufficient.

### Category B: Development Platform

Open hardware for firmware development and experimentation.

---

## Mandatory Requirements (MUST)

### Display

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| DISP-001 | E-ink/E-paper technology | Daylight readable, low power |
| DISP-002 | Minimum 6" diagonal | Comfortable for document reading |
| DISP-003 | Minimum 200 PPI | Clear text rendering |
| DISP-004 | 16 grayscale levels | Image rendering capability |
| DISP-005 | Partial refresh support | UI responsiveness |
| DISP-006 | Frontlight integrated | Night reading requirement |
| DISP-007 | Frontlight warm/cool adjust | Circadian consideration |

### Environmental

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| ENV-001 | IPX7 minimum water resistance | Outdoor/nature use |
| ENV-002 | Operating temp: 0°C to 40°C | All-season outdoor |
| ENV-003 | Storage temp: -20°C to 60°C | Vehicle storage |
| ENV-004 | Sunlight readable (100k lux) | Direct sunlight use |

### Power

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| PWR-001 | User-replaceable battery | Right-to-repair |
| PWR-002 | Minimum 7 days standby | Weekly charge cycle |
| PWR-003 | Minimum 30 hours active reading | Full day use |
| PWR-004 | USB-C charging | Universal standard |
| PWR-005 | Deep sleep < 50μA | Extend standby |

### Connectivity

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| CONN-001 | WiFi 802.11 b/g/n (2.4GHz) | Local sync |
| CONN-002 | Bluetooth 5.0+ | Peripheral support |
| CONN-003 | USB-C data transfer | Wired sync option |

### Storage

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| STOR-001 | Minimum 4GB internal | Document library |
| STOR-002 | MicroSD expansion slot | Right-to-repair, upgrade |
| STOR-003 | No mandatory cloud storage | Privacy requirement |

### Input

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| INPUT-001 | Physical page turn buttons | Reliable navigation |
| INPUT-002 | Power/wake button | Basic control |
| INPUT-003 | Touch screen (capacitive) | Optional but preferred |

---

## Desired Requirements (SHOULD)

### Display

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| DISP-101 | 7"+ diagonal preferred | Better document viewing |
| DISP-102 | > 300 PPI preferred | Sharper text |
| DISP-103 | Color e-ink (Kaleido/Gallery) | Design work viewing |

### Input

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| INPUT-101 | Stylus support (EMR/MPP) | Annotation capability |
| INPUT-102 | Pressure sensitivity (256+ levels) | Drawing quality |
| INPUT-103 | Palm rejection | Natural writing |

### Hardware Expansion

| Requirement | Specification | Rationale |
|-------------|---------------|-----------|
| EXP-101 | Magnetic attachment system | Accessories |
| EXP-102 | Pogo pin connector | Dock/keyboard |
| EXP-103 | GPIO breakout (dev versions) | Hacking capability |

---

## Right-to-Repair Requirements

### Serviceability

| Requirement | Specification |
|-------------|---------------|
| RTR-001 | Standard screws only (Phillips or Torx) |
| RTR-002 | No adhesive on replaceable components |
| RTR-003 | Battery accessible without full disassembly |
| RTR-004 | Screen replaceable as module |
| RTR-005 | Published disassembly guide |

### Documentation

| Requirement | Specification |
|-------------|---------------|
| RTR-101 | Full schematics published |
| RTR-102 | Bill of materials (BOM) available |
| RTR-103 | Spare parts purchasable |
| RTR-104 | Firmware source code available |
| RTR-105 | Hardware design files (KiCad/ECAD) |

### Repairability Score Target

Using iFixit methodology: **8/10 minimum**

```
Criteria:
├── Battery replacement without tools: +2
├── Standard fasteners only: +2
├── Modular components: +2
├── Published repair guides: +2
├── Spare parts available: +2
└── No serialized parts: +1
```

---

## Hardware Options Analysis

### Option A: Kobo Libra 2 (Daily Driver)

```
┌─────────────────────────────────────────────────────┐
│ KOBO LIBRA 2 ASSESSMENT                             │
├─────────────────────────────────────────────────────┤
│ Display: 7" Carta 1200, 300 PPI         ✓ DISP-002 │
│ Waterproof: IPX8                        ✓ ENV-001  │
│ Frontlight: ComfortLight PRO (warm/cool)✓ DISP-006 │
│ Battery: ~2 weeks                       ✓ PWR-002  │
│ Storage: 32GB                           ✓ STOR-001 │
│ Buttons: Physical page turns            ✓ INPUT-001│
│                                                     │
│ LIMITATIONS:                                        │
│ ├── Closed source firmware              ✗ RTR-104  │
│ ├── Battery glued (moderate effort)     ~ RTR-002  │
│ ├── No GPIO access                      ✗ EXP-103  │
│ └── KOReader installable but limited               │
│                                                     │
│ VERDICT: Best immediate daily driver option        │
│          Use for UX validation while building      │
│          custom solution                           │
└─────────────────────────────────────────────────────┘
```

### Option B: Open Book Touch (Development)

```
┌─────────────────────────────────────────────────────┐
│ OPEN BOOK TOUCH ASSESSMENT                          │
├─────────────────────────────────────────────────────┤
│ Display: 4.26" e-paper, touch          ~ DISP-002  │
│ Frontlight: 5W+5C LEDs, PWM            ✓ DISP-006  │
│ MCU: ESP32-S3                          ✓ hackable  │
│ Source: 100% open (HW + FW)            ✓ RTR-104   │
│ Waterproof: NOT built-in               ✗ ENV-001  │
│                                                     │
│ MITIGATION:                                         │
│ ├── IP68 waterproof pouch (~$20)                   │
│ └── Future: custom enclosure with O-rings          │
│                                                     │
│ VERDICT: Ideal for learning embedded               │
│          Build Artist-OS firmware here first       │
└─────────────────────────────────────────────────────┘
```

### Option C: Inkplate 6 MOTION (Custom Build)

```
┌─────────────────────────────────────────────────────┐
│ INKPLATE 6 MOTION ASSESSMENT                        │
├─────────────────────────────────────────────────────┤
│ Display: 6" 1024×758, 11 FPS           ✓ DISP-002  │
│ MCU: STM32H743 + ESP32-C3              ✓ powerful  │
│ Source: 100% open                      ✓ RTR-104   │
│ Frontlight: NOT built-in              ✗ DISP-006  │
│ Waterproof: NOT built-in              ✗ ENV-001   │
│                                                     │
│ CUSTOM ENCLOSURE NEEDED:                            │
│ ├── 3D printed housing with O-ring seals           │
│ ├── Side-mounted LED light guide                   │
│ ├── Membrane buttons (waterproof)                  │
│ └── Conformal coating on PCB                       │
│                                                     │
│ VERDICT: Best for final Artist-OS V1.0 hardware    │
│          Requires significant mechanical work      │
└─────────────────────────────────────────────────────┘
```

---

## Enclosure Design Targets (Custom Build)

### Mechanical Specifications

```
┌─────────────────────────────────────────────────────────┐
│                ENCLOSURE REQUIREMENTS                   │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Dimensions (target for 6" display):                    │
│  ├── Width: ~120mm                                      │
│  ├── Height: ~160mm                                     │
│  ├── Depth: < 10mm (thin profile)                       │
│  └── Weight: < 200g with battery                        │
│                                                         │
│  Materials:                                             │
│  ├── Body: Recycled ABS or PLA (3D printed proto)      │
│  ├── Production: Injection molded recycled plastic     │
│  ├── Seals: Silicone O-rings (Shore 50A)               │
│  └── Display: Gorilla Glass or similar (optional)      │
│                                                         │
│  Waterproofing Strategy:                                │
│  ├── IP67 minimum target                               │
│  ├── Ultrasonic welded seams (production)              │
│  ├── Membrane switches for buttons                     │
│  ├── Sealed USB-C port with gasket                     │
│  └── Gore-Tex pressure vent (optional)                 │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

### Frontlight Design

```
Side-lit LED light guide approach:

    ┌──────────────────────────────┐
    │                              │
    │         E-INK PANEL          │
    │                              │
    │     Light Guide (acrylic)    │
    │  ═══════════════════════════ │
LED ▶│  ░░░░░░░░░░░░░░░░░░░░░░░░░ │◀ LED
    │  ═══════════════════════════ │
    │                              │
    └──────────────────────────────┘

Components:
├── 5× warm white LEDs (2700K)
├── 5× cool white LEDs (6500K)
├── Edge-lit acrylic light guide
├── PWM driver (0-100% dimming)
└── Light sensor for auto-brightness
```

---

## Compliance & Certifications (Production)

For eventual commercial release:

| Certification | Region | Purpose |
|---------------|--------|---------|
| FCC Part 15 | USA | Radio emissions |
| CE Mark | EU | General compliance |
| RoHS | Global | Hazardous materials |
| WEEE | EU | E-waste disposal |
| UN38.3 | Global | Battery safety |
| IPX7/IPX8 | Global | Water resistance |

---

## Revision Notes

- v0.1: Initial draft based on research phase
- TODO: Validate requirements against actual Open Book Touch testing
- TODO: Update after 8 weeks of Kobo daily use
