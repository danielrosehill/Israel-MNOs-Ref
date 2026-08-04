# Market structure

Who owns what, who transmits for whom, and why "how many mobile networks does Israel have"
does not have a clean answer.

Verified 2026-08-04.

## Three radio networks

Roughly 9.2 million people, around 13.7 million mobile subscriptions, and **three physical
radio networks**:

1. **Pelephone's**, unshared.
2. **Cellcom's**, shared with Golan Telecom and Marathon 018 Xphone.
3. **PHI Networks**, the Partner / HOT Mobile joint venture (PLMN 425-28), operating since
   2016.

On top of those sit six licensed operators and around twenty virtual operators. Reuters put
the MVNO count at about 20 in November 2025; this dataset names nine with an identified
retail presence and files a further fourteen MCC 425 assignments as out of scope, which is
consistent once telematics firms, government assignments and infrastructure identities are
excluded.

## The six licensed operators

| Operator | PLMN | Type | Owns RAN | Holds spectrum | Group |
| --- | --- | --- | --- | --- | --- |
| Cellcom | 425-02 | MNO | yes | yes | — |
| Golan Telecom | 425-08 | MNO | no | yes | Cellcom Israel Ltd. |
| Marathon 018 Xphone | 425-09 | MNO | no | yes | — |
| Partner | 425-01 | MNO | yes | yes | — |
| Pelephone | 425-03 | MNO | yes | yes | Bezeq Israel Telecom |
| HOT Mobile | 425-07 | MNO | yes | yes | Altice International |

### The two awkward classifications

**Golan Telecom.** Launched 2012, the disruptor generally credited with collapsing Israeli
mobile tariffs. Signed a network partnership with Cellcom in April 2017 and was acquired by
Cellcom in August 2020, an approval the regulator had refused in 2016. It retains its
licence, brand, retail estate, PLMN and spectrum, but no independent radio network.

Kept at MNO level here because it holds spectrum in its own right and was a named party in
the 2020 5G auction. Functionally it is a brand on Cellcom's network — `status` is
`brand_only` for exactly this reason. **Anyone counting networks should not count Golan
separately; anyone resolving PLMN 42508 must.**

**Marathon 018 Xphone** (formerly Xfone 018, traded as We4G). Won spectrum as a new entrant
and is named inside the "Cellcom Golan Marathon" bidding group in the ITU's account of the
2020 auction. It holds PLMN 425-09 with a live VoWiFi endpoint, so it is a real operating
network identity rather than a dormant assignment.

Consumer-facing sources routinely list it as an MVNO on **Partner**, which contradicts its
membership of the Cellcom spectrum group. The dataset adopts Cellcom, on the strength of
the ITU document, and records the conflict in a `disputed` block rather than resolving it
silently. It may reflect a historical or partial wholesale arrangement. Unresolved.

## Subscriber estimates

Treat with care. Bases differ, and group-versus-brand boundaries are rarely stated.

| Operator | Estimate | As of | Basis |
| --- | --- | --- | --- |
| Cellcom (group) | ~3.3m | end 2025 | press estimate, "more than 3 million" |
| Partner | ~3.0m | end 2025 | press estimate, "more than 3 million" |
| Pelephone | 2.66m | Q3 2025 | **company report** — 1.35m on 5G, ARPU NIS 48 |
| HOT Mobile | ~1.95m | Nov 2025 | press estimate, "slightly less than 2 million"; ~15% share |
| Golan Telecom | 0.90m | Dec 2021 | third party — **stale**, not broken out since acquisition |

Pelephone's is the only figure with a primary source behind it, because Bezeq is listed and
reports it. Everything else is press characterisation.

The trap: whether Cellcom's number folds in Golan Telecom, and whether Partner's folds in
012 Mobile, is not stated by any source located. A 2021 third-party breakdown gives Cellcom
2.83m and Golan 0.90m separately, summing to 3.73m — noticeably above the "more than 3
million" of 2025. Either the base shrank, or the later figure is brand-only, or the two
sources count different things. Do not build a market-share calculation on these without
resolving that first.

## MVNO hosting

This is the weakest area of the dataset and the reason `confidence` exists as a field.

There is **no public register of Israeli wholesale agreements**. Host attribution rests
almost entirely on one undated SIM retailer's blog, which is the only source located that
maps every named Israeli MVNO to a parent network. Where a second source exists it
sometimes disagrees.

| MVNO | PLMN | Host (adopted) | Confidence |
| --- | --- | --- | --- |
| 012 Mobile | 425-24 | Partner | high — Partner owns 012 Smile, in-group |
| 019 Mobile (Azi Communications) | 425-19 | Partner | medium |
| Annatel (LB Annatel) | 425-26 | Partner | medium |
| YouPhone | — | Partner | medium |
| Rami Levy Communications | 425-16 | Pelephone | medium |
| Cellact | 425-18 | Pelephone | medium |
| Free Telecom / X2One | 425-12 | Pelephone | medium |
| 365 Telecom | 425-11 | Pelephone | medium |
| Home Cellular | 425-15 | Cellcom | low — single source |

Two notes on apparent contradictions:

**019 Mobile.** One source says Partner; another says it has operated since 2011 "using
Hot Mobile and Partner's infrastructure". These are probably the same statement. Partner
and HOT share one radio network through PHI Networks, so both descriptions point at the
same physical coverage.

**HOT Mobile hosts nobody in this dataset.** That is a finding, not an omission — no
located source places any MVNO on HOT Mobile as a distinct host. Given PHI Networks, an
MVNO nominally on Partner is on HOT's radio network too.

Several MVNOs — 019 Mobile, Annatel, Home Cellular, Cellact, Rami Levy, Free Telecom,
365 Telecom — hold their own PLMN codes, which makes them full rather than light MVNOs:
they run their own core network elements. YouPhone has no PLMN assignment in the ITU lists,
consistent with a light MVNO operating entirely under the host's network identity.

A useful independent signal: a live ePDG (VoWiFi) endpoint for a PLMN is good evidence the
network really operates rather than being a dormant paper assignment. Observed for 425-01,
02, 03, 07, 09, 19, 21 and 26.

## In flight: Pelephone / HOT Mobile

The largest open question in the Israeli market.

- **July 2025** — Pelephone offers Altice up to NIS 2bn for HOT Mobile. Rejected.
- **17 November 2025** — non-binding MoU at NIS 2.1bn (~$652m). 45-day due diligence, no
  exclusivity, extendable by 15 days.
- **19 January 2026** — the 60-day window closes with no binding agreement. Bezeq raises
  the offer to NIS 2.3bn (~$727m), conditional on exclusivity, valid to 22 January 2026.
- **After that** — nothing located as of 2026-08-04.

Completion needs both boards, the Ministry of Communications and the Israel Competition
Authority. The Cellcom/Golan precedent cuts both ways: refused in 2016, cleared in 2020.

If it completes it redraws the market. Pelephone (2.66m, own network) plus HOT Mobile
(~1.95m) would be the largest mobile operator in Israel — and HOT Mobile's radio network is
the PHI Networks joint venture with **Partner**, its competitor. What happens to that
joint venture, and to the jointly held 700 MHz / 2600 MHz / 3.5 GHz spectrum, is not
answered by anything published. Re-verify the `hot-mobile` record before relying on it; its
`status` is `merging`.

Background: Patrick Drahi has been divesting Altice assets to reduce group debt, which is
why HOT Mobile is on the market at all.

## Consolidation and competition

The shape of the market is the result of regulatory intervention followed by consolidation.

Liberalisation from 2013 let HOT Mobile and Golan Telecom in as disruptors. Blended ARPU
fell roughly 40% within five years. Monthly churn has historically run near 15%, and
Reuters noted plans starting around $6/month — low enough, the argument goes, to suppress
the margins that fund network investment.

The response has been consolidation (Cellcom/Golan 2020, Pelephone/HOT pending), network
sharing (PHI Networks 2016, Cellcom/Golan 2017), and passive infrastructure sharing
(2022 MoC approval covering Cellcom, Pelephone and PHI Networks). Cellcom and HOT raised
prices in January 2025; Cellcom's share price jumped 12.1% on the news, which says
something about how unusual an event that was.

Keep the two kinds of sharing distinct. **RAN sharing** means one radio network carrying
both operators' traffic — Partner/HOT, and Cellcom/Golan/Marathon. **Passive
infrastructure sharing** means shared sites, masts and power, with each operator still
transmitting its own carriers. The 2022 approval is the second kind, and treating it as the
first would wrongly collapse Israel's three networks into one.

## Palestinian operators inside MCC 425

Jawwal (425-05) and Ooredoo Palestine / Wataniya (425-06) share Israel's MCC. ITU
publications list them under the Israel country heading, which is a recurring source of
confusion in MCC/MNC datasets. They are recorded in `out_of_scope_plmn` so that a 425 code
always resolves to something, and are outside this dataset's scope.
