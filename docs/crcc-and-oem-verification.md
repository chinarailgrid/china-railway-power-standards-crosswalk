# CRCC Railway Product Certification & Chinese OEM Verification Guide

When sourcing safety-critical railway electrification, track, signaling, or traction-power equipment from China, verifying **who actually manufactures the hardware** and **whether their CRCC certificate covers the exact model and scope** is essential before issuing a purchase order.

## 1. What CRCC Certification Verifies

The **China Railway Test & Certification Centre (CRCC)** issues mandatory and voluntary product certification for railway infrastructure, signaling, traction power, and rolling-stock components deployed on China's national railway network.

- **Public lookup on ChinaRailGrid**: [https://www.chinarailgrid.com/crcc-verify](https://www.chinarailgrid.com/crcc-verify) indexes **5,190 active CRCC certificates** mapped to Chinese OEM plants and certified product models.
- **What to check on every CRCC certificate**:
  1. **Certificate status & expiry date** (Active vs. Suspended / Expired / Revoked).
  2. **Exact certified product scope & model designation** (a factory holding CRCC certification for insulator pins is not automatically certified for section insulators or tensioners).
  3. **Production facility address** (confirm the manufacturing site matches the factory audited for FAT, not an intermediary trading office).
  4. **Cited standard edition** (check whether the certificate cites the active edition, e.g., `TB/T 2075-2024` or `TB/T 2809-2026`, or a superseded edition).

## 2. OEM Factory vs. Trading Broker Checks

ChinaRailGrid audits Chinese manufacturers using Unified Social Credit Code (USCC) business-scope records, certification ledgers, and factory verification workflows documented at [https://www.chinarailgrid.com/verification](https://www.chinarailgrid.com/verification):

- **Manufacturing Hubs Dataset**: See [`data/manufacturing_hubs.csv`](../data/manufacturing_hubs.csv) covering all **16 Chinese railway & power manufacturing clusters** (e.g., Kunshan for track fasteners, Hengshui & Luoyang/Ruzhou & Baoji for OCS hardware, Yueqing for switchgear, Baoding for power transformers, Zhuzhou for traction systems, Pingxiang for porcelain & composite insulators).
- **Direct Blind RFQ**: Overseas operators, utilities, and EPC contractors can submit multi-item BOM inquiries directly to verified factories at [https://www.chinarailgrid.com/rfq](https://www.chinarailgrid.com/rfq) (100% free for buyers).
