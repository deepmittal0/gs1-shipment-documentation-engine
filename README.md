# GS1 Shipment Identifier Validator

![Project illustration](assets/project-illustration.jpg)

## Problem and solution
Validates GTIN-13, GTIN-14 and SSCC-18 using the GS1 modulo-10 checksum. It checks syntax and checksum, not identifier ownership or shipment authenticity.

```mermaid
flowchart LR
 A[Input] --> B[Validation]
 B --> C[Decision logic]
 C --> D[Result]
```

## Quick start
Python 3.11+; no third-party dependencies.

```bash
python gs1_validate.py 4006381333931
python -m unittest discover -s tests
```

## Limitations and next steps
PDF labels and batch CSV export remain future additions.
