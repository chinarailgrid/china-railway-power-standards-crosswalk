# China Railway & Power Equipment Standards Crosswalk

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25724361-007ec6.svg)](https://doi.org/10.5281/zenodo.25724361) [![License: CC BY 4.0](https://img.shields.io/badge/License-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

Open, machine-readable bibliographic dataset and engineering reference mapping Chinese railway electrification, track, signaling, and power-grid standards (`TB/T`, `GB/T`, `TB`, `CJJ/T`) to international reference frameworks (`IEC`, `EN`, `ISO`, `IEEE`, `UIC`, `AREMA`).

Maintained by **[ChinaRailGrid](https://www.chinarailgrid.com/)** (`华轨电`), indexing **3,489 Chinese OEM factories**, **8,716 equipment & spare-part models**, **5,190 active CRCC railway product certificates**, and **5,013 technical standards** (375,500 clauses, 88,955 tables, 92,502 extracted spec facts).

## What This Repository Contains

| Dataset / Guide | Format | Records | Description |
|---|---|---:|---|
| [`data/standards_crosswalk.csv`](data/standards_crosswalk.csv) ([JSON](data/standards_crosswalk.json)) | CSV / JSON | 784 | Curated bibliographic & lifecycle dataset: **270 CRCC-cited** railway standards, **430 official IEC/EN/ISO adoption mappings** (`IDT`/`MOD`/`NEQ`), and **84 superseded editions** with `replaced_by` chains |
| [`data/standards_hubs.csv`](data/standards_hubs.csv) ([JSON](data/standards_hubs.json)) | CSV / JSON | 38 | All 38 ChinaRailGrid international/Chinese standard hubs with live OEM & model counts |
| [`data/flagship_procurement_guides.csv`](data/flagship_procurement_guides.csv) ([JSON](data/flagship_procurement_guides.json)) | CSV / JSON | 16 | 16 PDF-verified cross-standard EPC procurement guides (6 languages on main site) |
| [`data/manufacturing_hubs.csv`](data/manufacturing_hubs.csv) ([JSON](data/manufacturing_hubs.json)) | CSV / JSON | 16 | 16 Chinese railway & power manufacturing clusters with provinces, ports, and OEM counts |
| [`data/equipment_taxonomy.csv`](data/equipment_taxonomy.csv) ([JSON](data/equipment_taxonomy.json)) | CSV / JSON | 38 | 6 core engineering sectors x 38 specialized equipment subcategories |

### Domain Reference Documents

- [Overhead Contact System (OCS) & Catenary Standards](docs/ocs-catenary-standards.md): `TB/T 2809-2026`, `TB/T 2075-2024`, `GB/T 25020.1-2025`, `TB/T 3329-2013`, `TB 10009-2016` vs. `EN 50119` / `EN 50149` / `EN 1992-4`
- [Traction Power, Insulation, Grounding & Pantograph Interface](docs/traction-power-grounding-pantograph.md): `GB/T 1402-2025`, `GB/T 43790-2024`, `GB/T 21561.1-2025`, `TB/T 1842.3-2016`, `GB/T 26218`, `TB 10180-2016`, `CJJ/T 49-2020`
- [Track Fastenings & Railway Signaling](docs/track-fastenings-signaling.md): `TB/T 3395-2015`, `TB/T 1495`, `TB/T 3065`, `TB/T 2476-2017`, `TB/T 1869`
- [CRCC Certification & Chinese OEM Verification](docs/crcc-and-oem-verification.md): Checking certificate scope, expiry, and USCC factory scope

## Flagship Cross-Standard Procurement Guides (16)

| Flagship Engineering Procurement Guide | Standards Covered | Languages |
|---|---|---|
| [China Conventional Rail Fastenings (Types I, II, III): Procurement & Cross-Standard Guide](https://www.chinarailgrid.com/guides/china-conventional-rail-fastenings-type-i-ii-iii-procurement-guide) | `CRCC, TB/T 1495, TB/T 3065, TB/T 3570` | [EN](https://www.chinarailgrid.com/guides/china-conventional-rail-fastenings-type-i-ii-iii-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-conventional-rail-fastenings-type-i-ii-iii-procurement-guide) |
| [China Copper Alloy Contact Wires (TB/T 2809-2026): Procurement & Cross-Standard Guide](https://www.chinarailgrid.com/guides/china-copper-alloy-contact-wire-tbt-2809-2026-procurement-guide) | `CRCC, TB/T 2075, TB/T 2809` | [EN](https://www.chinarailgrid.com/guides/china-copper-alloy-contact-wire-tbt-2809-2026-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-copper-alloy-contact-wire-tbt-2809-2026-procurement-guide) |
| [China High-Speed Rail Fastenings (Types IV, V, WJ-7, WJ-8): Procurement & Cross-Standard Guide](https://www.chinarailgrid.com/guides/china-high-speed-rail-fastenings-type-iv-v-wj7-wj8-procurement-guide) | `CRCC, TB/T 1495, TB/T 3395` | [EN](https://www.chinarailgrid.com/guides/china-high-speed-rail-fastenings-type-iv-v-wj7-wj8-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-high-speed-rail-fastenings-type-iv-v-wj7-wj8-procurement-guide) |
| [China OCS Cantilever, Registration & Tunnel Support Devices (TB/T 2075.1/.3/.4/.22-2024): Procurement Guide](https://www.chinarailgrid.com/guides/china-ocs-cantilever-registration-tunnel-support-procurement-guide) | `CRCC, TB/T 2075` | [EN](https://www.chinarailgrid.com/guides/china-ocs-cantilever-registration-tunnel-support-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-ocs-cantilever-registration-tunnel-support-procurement-guide) |
| [China OCS Terminal Anchor Clamps & Integrated Droppers (TB/T 2075.5/.7-2024): Procurement Guide](https://www.chinarailgrid.com/guides/china-ocs-clamps-droppers-anchoring-fittings-procurement-guide) | `CRCC, TB/T 2075` | [EN](https://www.chinarailgrid.com/guides/china-ocs-clamps-droppers-anchoring-fittings-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-ocs-clamps-droppers-anchoring-fittings-procurement-guide) |
| [China OCS Steel & Prestressed Concrete Poles (GB/T 25020.1-2025 & TB/T 2286-2020): Procurement Guide](https://www.chinarailgrid.com/guides/china-ocs-steel-concrete-poles-gbt-25020-tbt-2286-procurement-guide) | `CRCC, GB/T 25020, TB/T 2286` | [EN](https://www.chinarailgrid.com/guides/china-ocs-steel-concrete-poles-gbt-25020-tbt-2286-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-ocs-steel-concrete-poles-gbt-25020-tbt-2286-procurement-guide) |
| [China OCS Tensioning & Tunnel Anchoring Devices (TB/T 2075.12/.13/.14/.23-2024): Procurement Guide](https://www.chinarailgrid.com/guides/china-ocs-tensioning-devices-tunnel-anchoring-procurement-guide) | `CRCC, TB/T 2075` | [EN](https://www.chinarailgrid.com/guides/china-ocs-tensioning-devices-tunnel-anchoring-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-ocs-tensioning-devices-tunnel-anchoring-procurement-guide) |
| [China Pantograph & Carbon Contact Strip Interface (GB/T 21561.1-2025 & TB/T 1842.3-2016): Procurement Guide](https://www.chinarailgrid.com/guides/china-pantograph-contact-wire-interface-procurement-guide) | `CRCC, GB/T 21561, TB/T 2075, TB/T 2809` | [EN](https://www.chinarailgrid.com/guides/china-pantograph-contact-wire-interface-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-pantograph-contact-wire-interface-procurement-guide) |
| [China Railway Signaling Cables (TB/T 2476.1 to .4-2017): Procurement & Cross-Standard Guide](https://www.chinarailgrid.com/guides/china-railway-signaling-cables-tbt-2476-procurement-guide) | `CRCC, TB/T 2476` | [EN](https://www.chinarailgrid.com/guides/china-railway-signaling-cables-tbt-2476-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-railway-signaling-cables-tbt-2476-procurement-guide) |
| [China Railway Signaling Transformers (TB/T 1869.3/.4/.6/.7): Procurement & Cross-Standard Guide](https://www.chinarailgrid.com/guides/china-railway-signaling-transformers-tbt-1869-procurement-guide) | `CRCC, TB/T 1869` | [EN](https://www.chinarailgrid.com/guides/china-railway-signaling-transformers-tbt-1869-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-railway-signaling-transformers-tbt-1869-procurement-guide) |
| [China OCS Insulators & Heavy-Pollution Selection (TB/T 3199, GB/T 26218 & GB/T 22079): Procurement Guide](https://www.chinarailgrid.com/guides/china-ocs-insulators-pollution-selection-tbt-3199-gbt-26218-procurement-guide) | `ANSI C29, CRCC, GB/T 26218, TB/T 3037, TB/T 3199` | [EN](https://www.chinarailgrid.com/guides/china-ocs-insulators-pollution-selection-tbt-3199-gbt-26218-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-ocs-insulators-pollution-selection-tbt-3199-gbt-26218-procurement-guide) |
| [China OCS Tunnel Embedded Anchor Channels (TB/T 3329-2013): Engineering & Procurement Guide](https://www.chinarailgrid.com/guides/china-ocs-tunnel-embedded-channels-tbt-3329-procurement-guide) | `CRCC, TB/T 2074-2020, TB/T 2075, TB/T 3329` | [EN](https://www.chinarailgrid.com/guides/china-ocs-tunnel-embedded-channels-tbt-3329-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-ocs-tunnel-embedded-channels-tbt-3329-procurement-guide) |
| [China Pantograph-Catenary Interaction Criteria (GB/T 43790-2024 vs EN 50367 / IEC 62486): Procurement Guide](https://www.chinarailgrid.com/guides/china-pantograph-catenary-interaction-gbt-43790-2024-procurement-guide) | `CRCC, GB/T 21561, GB/T 43790, TB/T 2075, TB/T 2809` | [EN](https://www.chinarailgrid.com/guides/china-pantograph-catenary-interaction-gbt-43790-2024-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-pantograph-catenary-interaction-gbt-43790-2024-procurement-guide) |
| [China Railway Grounding & Metro Stray Current (TB 10180, TB/T 3479, CJJ/T 49): Procurement Guide](https://www.chinarailgrid.com/guides/china-railway-grounding-stray-current-tb-10180-tbt-3479-procurement-guide) | `CJJ/T 49, CRCC, TB 10180, TB/T 2075, TB/T 3479` | [EN](https://www.chinarailgrid.com/guides/china-railway-grounding-stray-current-tb-10180-tbt-3479-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-railway-grounding-stray-current-tb-10180-tbt-3479-procurement-guide) |
| [China Railway OCS Design & Acceptance Standards (TB 10009-2016, TB 10421-2018, TB 10758-2018) vs EN 50119:2020: EPC Procurement Guide](https://www.chinarailgrid.com/guides/china-railway-ocs-design-acceptance-tb-10009-tb-10421-procurement-guide) | `CRCC, TB 10009, TB 10421, TB 10758, TB/T 2075, TB/T 2809` | [EN](https://www.chinarailgrid.com/guides/china-railway-ocs-design-acceptance-tb-10009-tb-10421-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-railway-ocs-design-acceptance-tb-10009-tb-10421-procurement-guide) |
| [China Traction Supply Voltages (GB/T 1402-2025): EPC Procurement & IEC 60850 / EN 50163 Crosswalk](https://www.chinarailgrid.com/guides/china-traction-supply-voltages-gbt-1402-2025-procurement-guide) | `CRCC, GB/T 1402, IEC 60076, IEC 62271-200` | [EN](https://www.chinarailgrid.com/guides/china-traction-supply-voltages-gbt-1402-2025-procurement-guide) / [ZH](https://www.chinarailgrid.com/zh/guides/china-traction-supply-voltages-gbt-1402-2025-procurement-guide) |

## Standard Hubs Quick Reference

| Standard Hub | Scope / Crosswalk Reference | OEMs | Live Page |
|---|---|---:|---|
| `ANSI C29` | GB/T 1001.1 / JB/T 9677 | 97 | [Inspect](https://www.chinarailgrid.com/standards/ansi-c29) |
| `CJJ/T 49` | EN 50122-2:1999 / EN 50122-2:2022 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/cjj-t-49) |
| `CRCC` | CRCC / TB/T Mandatory Spec | 1231 | [Inspect](https://www.chinarailgrid.com/standards/crcc) |
| `EN 45545-2` | TB/T 3237 | 4 | [Inspect](https://www.chinarailgrid.com/standards/en-45545-2) |
| `EN 50155` | GB/T 25119 / TB/T 3021 | 3 | [Inspect](https://www.chinarailgrid.com/standards/en-50155) |
| `GB/T 1402` | IEC 60850:2014 (MOD) / EN 50163:2004+A3:2022 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/gb-t-1402) |
| `GB/T 21561` | IEC 60494-1 / EN 50206-1 / EN 50367 (Ref.) | 1 | [Inspect](https://www.chinarailgrid.com/standards/gb-t-21561) |
| `GB/T 25020` | EN 50119 / EN 1090 / ISO 1461 (Ref.) | 1 | [Inspect](https://www.chinarailgrid.com/standards/gb-t-25020) |
| `GB/T 26218` | IEC 60815-1/-2/-3/-4 (MOD) | 0 | [Inspect](https://www.chinarailgrid.com/standards/gb-t-26218) |
| `GB/T 43790` | IEC 62486:2017 (MOD) / EN 50367 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/gb-t-43790) |
| `IEC 60076` | GB/T 1094.1 - GB/T 1094.11 | 179 | [Inspect](https://www.chinarailgrid.com/standards/iec-60076) |
| `IEC 62271-200` | GB/T 3906 | 393 | [Inspect](https://www.chinarailgrid.com/standards/iec-62271-200) |
| `IEEE C57.12` | GB/T 6451 (60 Hz Export Spec) | 2 | [Inspect](https://www.chinarailgrid.com/standards/ieee-c57) |
| `ISO 22163` | ISO/TS 22163 / IRIS Rev.04 | 6 | [Inspect](https://www.chinarailgrid.com/standards/iso-22163) |
| `Q/CR 562` | Q/CR 562.1~562.4 | 40 | [Inspect](https://www.chinarailgrid.com/standards/q-cr-562) |
| `TB 10009` | EN 50119:2020 / EN 50124-1 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/tb-10009) |
| `TB 10180` | EN 50122-1 / IEC 62128-1 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/tb-10180) |
| `TB 10421` | EN 50119:2020 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/tb-10421) |
| `TB 10758` | EN 50119:2020 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/tb-10758) |
| `TB/T 1495` | TB/T 1495-2020 | 68 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-1495) |
| `TB/T 1869` | EN 50125-3 / EN 50121-4 / EN 50122-1 (Ref.) | 1 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-1869) |
| `TB/T 2074-2020` | TB/T 2074-2020 | 4 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-2074-2020) |
| `TB/T 2075` | TB/T 2075-2024 | 17 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-2075) |
| `TB/T 2286` | EN 12843 / EN 50119 (Ref.) | 2 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-2286) |
| `TB/T 2476` | EN 50288 / EN 50575 / IEC 60332-3 (Ref.) | 8 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-2476) |
| `TB/T 2809` | TB/T 2809-2026 | 10 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-2809) |
| `TB/T 3036-2016` | TB/T 3036-2016 | 2 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3036-2016) |
| `TB/T 3037` | TB/T 3037 | 6 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3037) |
| `TB/T 3065` | TB/T 3065-2020 | 73 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3065) |
| `TB/T 3199` | IEC 62217 / IEC 60815 / EN 50119 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3199) |
| `TB/T 3252` | TB/T 3252-2022 | 9 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3252) |
| `TB/T 3329` | EN 1992-4 / EAD 330008 (ETA) / ISO 1461 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3329) |
| `TB/T 3395` | TB/T 3395.1~3395.5 | 20 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3395) |
| `TB/T 3479` | EN 50122-1 / IEC 62128-1 (Ref.) | 0 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3479) |
| `TB/T 3570` | TB/T 3570-2021 | 32 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-3570) |
| `TB/T 412` | TB/T 412-2020 | 18 | [Inspect](https://www.chinarailgrid.com/standards/tb-t-412) |
| `UIC 60 / EN 13674-1` | GB/T 2585 (60 kg/m Rail) | 7 | [Inspect](https://www.chinarailgrid.com/standards/uic-60) |

## Live Verification Tools on ChinaRailGrid

- **Live Standards Status Engine (5,013 standards)**: [https://www.chinarailgrid.com/standards](https://www.chinarailgrid.com/standards)
- **Public CRCC Certificate Lookup (5,190 active certs)**: [https://www.chinarailgrid.com/crcc-verify](https://www.chinarailgrid.com/crcc-verify)
- **Audited Chinese OEM Directory (3,489 factories)**: [https://www.chinarailgrid.com/suppliers](https://www.chinarailgrid.com/suppliers)
- **Equipment & Spare-Part Models (8,716 models)**: [https://www.chinarailgrid.com/products](https://www.chinarailgrid.com/products)
- **Verification Methodology**: [https://www.chinarailgrid.com/verification](https://www.chinarailgrid.com/verification)

## Scope, Accuracy & Copyright Notice

1. **No automatic parity**: A Chinese `TB/T` or `GB/T` standard listed alongside an `IEC`, `EN`, `UIC`, or `AREMA` standard is a technical reference crosswalk, not a claim of contractual equivalence. Always verify dimensional envelopes, material grades, and type-test requirements against the governing contract standard.
2. **Metadata only**: This repository publishes bibliographic records, lifecycle dates, official adoption notices (`IDT`/`MOD`/`NEQ`), and non-normative summaries. Full normative text and copyrightable tables remain with their respective issuing organizations.
3. **Validation**: Run `python scripts/validate_dataset.py` to verify CSV/JSON integrity.

## Citation, Sister Datasets & License

Licensed under [CC-BY-4.0](LICENSE). Permanently archived and mirrored across open-science and developer platforms:

- **All Versions (Zenodo Concept DOI)**: [https://doi.org/10.5281/zenodo.25724361](https://doi.org/10.5281/zenodo.25724361)
- **Version `v2026.12.1` DOI**: [https://doi.org/10.5281/zenodo.25724362](https://doi.org/10.5281/zenodo.25724362) ([Zenodo Record](https://zenodo.org/records/25724362))
- **Hugging Face Datasets (5 interactive CSV subsets)**: [https://huggingface.co/datasets/chinarailgrid/china-railway-power-standards-crosswalk](https://huggingface.co/datasets/chinarailgrid/china-railway-power-standards-crosswalk)
- **Kaggle Public Dataset**: [https://www.kaggle.com/datasets/chinarailgrid/china-railway-and-power-standards-crosswalk](https://www.kaggle.com/datasets/chinarailgrid/china-railway-and-power-standards-crosswalk)
- **Sister Dataset #1 (Standards Citation Graph, 5,013 nodes x 48,145 edges)**: [Zenodo DOI `10.5281/zenodo.25729678`](https://doi.org/10.5281/zenodo.25729678) · [GitHub](https://github.com/chinarailgrid/china-railway-power-standards-citation-graph) · [Hugging Face](https://huggingface.co/datasets/chinarailgrid/china-railway-power-standards-citation-graph) · [Kaggle](https://www.kaggle.com/datasets/chinarailgrid/china-railway-power-standards-citation-graph)
- **Sister Dataset #2 (CRCC Certification Registry, 5,190 certs / 288 rules)**: [Zenodo DOI `10.5281/zenodo.25729680`](https://doi.org/10.5281/zenodo.25729680) · [GitHub](https://github.com/chinarailgrid/china-crcc-railway-certification-registry) · [Hugging Face](https://huggingface.co/datasets/chinarailgrid/china-crcc-railway-certification-registry) · [Kaggle](https://www.kaggle.com/datasets/chinarailgrid/china-crcc-railway-certification-registry)

Machine-readable citation metadata is provided in [`CITATION.cff`](CITATION.cff) (supported by GitHub's "Cite this repository" BibTeX/APA generator).

---

Maintained by [ChinaRailGrid](https://www.chinarailgrid.com/) · Powered by [isot.si](https://isot.si/) (websites, engineering tools, and verified corpora).
