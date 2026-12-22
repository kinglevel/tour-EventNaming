# EventNaming

Draft 0.3.0 · Equipment names for event production

A rental technician should be able to read a label and recognise the equipment it belongs to. EventNaming supplies consistent suggestions for tight spaces. The operator approves the final wording. The first profile serves [CaseQR](https://github.com/kinglevel/tour-caseQR).

## Try it offline

Python 3.8+ with the standard library is sufficient. Keep [eventnaming.py](eventnaming.py) beside [naming.json](naming.json).

```sh
python3 eventnaming.py "Mac Aura XIP" --accessory front
python3 eventnaming.py "Martin MAC Aura XIP" --manufacturer Martin
python3 -B -m unittest
```

| Operator input | Accessory or option | Suggested label |
| --- | --- | --- |
| Mac Aura | wheelboard | `MAC AURA WB` |
| Mac Aura XIP | front | `MAC AURA XIP FRT` |
| Power Distribution 125A | | `PWR DIST 125A` |
| Wireless Receiver Rack | | `WLS RX RACK` |
| Martin MAC Aura XIP | manufacturer Martin | `MAC AURA XIP` |

## CaseQR rules

The [versioned dictionary](naming.json) defines the alphabet, maximum length, word replacements and suffix pairs. Each pair lists the preferred form first. These are project conventions. The preference for readable wording when space permits follows the approach in [MIL-STD-129R](https://www.dla.mil/Portals/104/Documents/LandAndMaritime/BP%20Selling%20to%20L%20and%20M/LM_MIL-STD-129R_140218.pdf#page=38).

1. Require an operator spelling for non-ASCII input. Uppercase ASCII and collapse whitespace. Reject unsupported punctuation.
2. Keep the parent wording and append the preferred accessory suffix if supplied. Try its compact form next.
3. If neither fits, replace whole space-delimited words using the dictionary and retry both suffix forms. Preserve model tokens, numbers and units. Do not convert quantities or infer manufacturer names.
4. Only when the operator explicitly supplies an exact leading manufacturer, retry without that prefix if needed. Flag the omission in the result.
5. If nothing fits, ask for a manual label. Never cut the string to length. Always offer review before printing, especially when dictionary words occur in product names.
6. Validate the final name with `validate(name)`. Require 1–16 characters including at least one non-space character. The approved string is the only equipment name printed and encoded. Suggestions do not change the parent record.

Names need not be unique. Software uses CaseQR UUIDs for identity and structured fields for orientation and accessory type. [EventColoring](https://github.com/kinglevel/tour-EventColoring) supplies separate department and colour conventions.

## Maintaining the dictionary

Keep existing alphabet positions stable because CaseQR proposes to use their indices as six-bit codes. Coordinate any incompatible encoding change with a CaseQR format version. Update the dictionary version and regression tests when changing suggestions. Existing labels retain their approved wording.

## Measurement labels

Use these compact uppercase tokens across event labels. They are display conventions. Technical records keep their original units and values. For example, the [SI symbol for metre](https://www.bipm.org/en/measurement-units/si-base-units) is lowercase `m`.

In an explicit measurement token, `M` always means metres. A token joins the numeric value and suffix without a space. Thus `10M` means ten metres and `10MI` means ten miles. Interpret the entire suffix, never just its first letter. A model name such as `M32` stays unchanged. Do not infer units from the operator’s region.

Use the unit supplied by the operator. US spellings ending in `meter` are accepted alongside `metre`. The [NIST conversion card](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.365-2024.pdf) gives conventional unit symbols. Uppercase display tokens are local to EventNaming. In particular, `T` means metric tonne, `UST` means US short ton and `UKT` means imperial long ton. Reject ambiguous `ton` input.

| Input key | Meaning | Token | Example |
| --- | --- | --- | --- |
| metre | Cable or equipment length | M | DMX CABLE 10M |
| millimetre | Millimetre | MM | 25MM |
| centimetre | Centimetre | CM | 50CM |
| kilometre | Kilometre | KM | 2KM |
| inch | Inch | IN | 19IN |
| foot | Foot | FT | 25FT |
| yard | Yard | YD | 5YD |
| mile | Mile | MI | 1MI |
| kilogram | Kilogram | KG | 50KG |
| pound | Pound | LB | 100LB |
| short_ton | Short ton | UST | 2UST |
| long_ton | Long ton | UKT | 1UKT |
| ampere | Current rating | A | PWR DIST 125A |
| tonne | Metric tonnes | T | CHAIN HOIST 1T |
| channel | Channel count | CH | MIXER 32CH |
| rack_unit | Rack height | U | AMP RACK 12U |

```sh
python3 eventnaming.py "Power Distribution" --measure 125 ampere
python3 eventnaming.py "DMX Cable" --measure 2,5 metre
python3 eventnaming.py "DMX Cable" --measure 25 foot
```

Pass a numeric string and explicit unit key. Use a decimal point or decimal comma without thousands separators. Print a decimal point and preserve supplied digits. Channel counts must be whole numbers. Place the token after the equipment name and before any accessory suffix. Never round, convert, or remove a rating to fit.

The text input is a label, not a measurement parser. Use the structured option for quantities. Avoid case-sensitive unit expressions in free text because uppercasing can change their meaning. Keep model identifiers such as K2 intact. Never infer load limits or actual contents from a name.

## Community and licence

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Security](SECURITY.md)

The original code, specifications, examples, data and documentation in this project are licensed under the [Apache License 2.0](LICENSE). Commercial and proprietary implementations are welcome. You can implement the format without registration or fees. Follow the licence terms when redistributing project material. Third-party works and trademarks remain subject to their own terms.
