# Israeli spectrum

What is held, by whom, and the two events that shaped the current picture: the August 2020
multi-spectrum auction and the 31 December 2025 shutdown of 2G and 3G.

Verified 2026-08-04.

## Three spectrum groups, not five operators

The single most useful thing to know about Israeli spectrum is that it is held by **three
groups**, not by each operator individually:

| Group | Members | Radio network |
| --- | --- | --- |
| Pelephone | Pelephone | Its own, no RAN sharing |
| Cellcom Golan Marathon | Cellcom, Golan Telecom, Marathon 018 Xphone | Cellcom's |
| Partner HOT | Partner, HOT Mobile | PHI Networks joint venture (PLMN 425-28) |

These are the names the groups bid under in the 2020 5G auction, per the ITU country
profile. Any statement of the form "Israel has five mobile networks" is counting licences,
not radio networks. There are three.

## The August 2020 multi-spectrum auction

Run by the Ministry of Communications as a combinatorial clock auction with a Vickrey
second-price rule, with NIS 500m of grants and spectrum-fee reductions attached as
deployment incentives.

Spectrum offered:

| Band | Total offered | Block size | Blocks |
| --- | --- | --- | --- |
| 700 MHz (I) | 2×25 MHz | 2×5 MHz | 5 |
| 700 MHz (II) | 2×5 MHz | 2×5 MHz | 1 |
| 2600 MHz (I) | 2×40 MHz | 2×10 MHz | 4 |
| 2600 MHz (II) | 2×20 MHz | 2×10 MHz | 2 |
| 3600–3800 MHz | 200 MHz TDD | 20 MHz | 10 |
| 3500–3600 MHz | 100 MHz TDD | 10 MHz | 10 |

**All three groups won identical allocations**, which is the detail most secondary
coverage gets wrong by reporting only one operator's holding:

- 2×10 MHz at 700 MHz
- 2×20 MHz at 2600 MHz
- 100 MHz in 3500–3800 MHz

Licence terms: 700 MHz for 15 years; 2600 MHz and 3.5 GHz for 10 years, both renewable.
Payments were deferred to 2022 so operators could put capital into network build first.

Fees paid: Cellcom's group NIS 115m, Pelephone NIS 88m, Partner and HOT jointly NIS 62.3m.

The 700 MHz band in Israel is laid out as three 10 MHz FDD blocks — 703/713/723–733 MHz
uplink against 758/768/778–788 MHz downlink — which is exactly one block per spectrum
group, consistent with the identical-allocation outcome.

The 2600 MHz award was explicitly dual-purpose: usable for LTE initially, intended for NR
once traffic migrates. The 3.5 GHz award was 5G-only from the start.

## Bands in service

National inventory, aggregated across operators. Per-operator detail is in
`data/operators.json`; per-operator attribution is weaker than the national picture
because the only public sources for it are crowd-maintained.

**LTE**

| Band | MHz | Notes |
| --- | --- | --- |
| B1 | 2100 | Refarmed from UMTS |
| B3 | 1800 | The primary Israeli LTE capacity layer |
| B5 | 850 | Pelephone's legacy holding, LTE since about 2009 |
| B7 | 2600 | From the 2020 auction |
| B8 | 900 | Freed by the 2G shutdown; per-operator redeployment unconfirmed |
| B28 | 700 | From the 2020 auction, APT band plan |
| B32 | 1500 | Supplemental downlink; listed nationally, no operator attribution found |

**5G NR**

| Band | MHz | Notes |
| --- | --- | --- |
| n28 | 700 | 2×10 MHz per group. The coverage layer |
| n78 | 3500–3800 | 100 MHz per group. The capacity layer |

5G launched commercially in Israel in September/October 2020, immediately after the
concessions were formally awarded. Pelephone reported about 1.35 million subscribers on 5G
packages out of 2.66 million total as at Q3 2025 — a little over half, which is a
reasonable proxy for national 5G take-up.

There is no live mmWave deployment recorded here. A 2023 mmWave auction appears in
spectrum-tracking calendars; no award outcome was located, and nothing in this dataset
depends on it.

## The 2G/3G shutdown

Israel switched off 2G and 3G nationally on **31 December 2025**. From 1 January 2026 only
4G VoLTE and 5G devices get service.

Timeline:

- June 2021 — MoC publishes the decision.
- 1 January 2022 — import of 2G/3G-only handsets banned.
- January 2023 — activation of new 2G/3G devices on networks prohibited. Enforcement was
  deferred by six months after pressure from the haredi community over the availability of
  compliant "kosher" handsets.
- 13 September 2023 — MoC reminder issued.
- 10 July 2025 — final MoC reminder; final-stage notice.
- 31 December 2025 — networks off.

The stated rationale was spectrum: 800, 850 and 900 MHz are high-quality coverage
frequencies and were being consumed by low-efficiency legacy carriers.

**Why this matters beyond handsets.** The MoC's own impact list names defibrillators, home
emergency buttons, electric gates, fire suppression systems, alarm systems, wireless
relays, in-car emergency buttons, presence-reporting systems, electricity and water meters,
EV charging stations, personal-alarm systems, home medical safety equipment, medical
monitoring, smart agriculture and smart city systems. Any Israeli deployment of 2G-only IoT
hardware is dead as of 1 January 2026 regardless of what the vendor says, and such kit is
reportedly still on sale.

Consequence for this dataset: every GSM and UMTS band is `status: retired` or absent, not
`live`. Several third-party frequency databases have not been updated for the shutdown and
still show GSM 900/1800 and UMTS 850/2100 as active for Israeli operators. Do not trust
them on this point.

## Open

- Which operators have actually refarmed 900 MHz, and to LTE or NR. Recorded as
  `inferred` / `status: unknown`.
- Whether B32 (1500 MHz SDL) is deployed by any operator, or is an artefact of a
  crowd-maintained database.
- Whether the 2600 MHz holdings have been refarmed from LTE (B7) to NR (n7/n38), as the
  auction anticipated.
- Outcome of the 2023 mmWave auction.

## Sources

Full register with reliability notes in `data/operators.json` under `sources`. The load
bearing ones for this document:

- ITU country profile, *5G in Israel* (2020) — the auction outcome, primary.
- Specure, *Israel launches 5G auction* — the lot structure.
- Developing Telecoms, *Israel shares out 5G spectrum* — fees per group.
- spectrummonitoring.com Israel chart — the 700 MHz block layout.
- Israel MoC 2G/3G decommissioning notices, via CAICT and Entirety compliance trackers.
- frequencycheck.com — national band inventory. Crowd-maintained; treat per-operator
  attribution as `reported` at best.
