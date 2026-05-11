# SFDR Article 6 / 8 / 9 Classification Tool

Classifies financial products under the **Sustainable Finance Disclosure Regulation** (EU 2019/2088) and scores disclosure completeness against RTS Level 2 templates — covering pre-contractual, periodic, website, and entity-level obligations.

## What It Does

1. **Classifies** financial products as Article 6, 8, or 9 using the regulatory decision tree
2. **Validates** the designated classification against assessed characteristics
3. **Flags greenwashing risks** — misaligned claims, weak binding elements, DNSH gaps
4. **Scores disclosures** against all applicable RTS requirements (0–3 quality scale)
5. **Detects downgrade risk** — e.g. Art. 9 funds unable to meet taxonomy alignment claims

## Article Classification Framework

| Article | Label | Core Requirement | Disclosure Template |
|---------|-------|-----------------|-------------------|
| **Art. 6** | No sustainability claim | Sustainability risk integration disclosure | Narrative only |
| **Art. 8** | ESG characteristics promoted | Binding investment elements + good governance | Annex II/III (pre-contractual) |
| **Art. 9** | Sustainable investment objective | All investments sustainable; DNSH mandatory | Annex IV/V (pre-contractual) |

## Disclosure Coverage

For each article, the tool assesses four disclosure layers:

| Layer | Description |
|-------|-------------|
| **Pre-contractual** | Prospectus / KID disclosures (RTS templates) |
| **Periodic** | Annual report sustainability section |
| **Website** | Art. 10 mandatory website publication |
| **Entity-level** | PAI statement, sustainability risk policy, remuneration |

## Key Features

- **Decision tree classifier** — walks through Art. 6 → 8 → 9 criteria systematically
- **Greenwashing flag engine** — 8 Art. 8 risk patterns, 7 Art. 9 risk patterns
- **PAI indicator register** — all 14 mandatory indicators + optional indicators
- **RTS template mapping** — Annex II–IX correctly mapped to product type
- **ESMA naming guidelines** — Nov 2024 updates flagged (applies May/Nov 2025)
- **SFDR Review status** — proposed category restructuring noted
- **CSV export** — full disclosure register, Power BI ready

## Sample Output

```
SFDR — Example Climate Transition Fund
  Designated:     Article 9
  Assessed:       Article 9  ✓
  Downgrade risk: Low
  Disclosure:     80.6%

  Pre-contractual   ████████████████████  87.2%
  Periodic          ████████████████░░░░  79.6%
  Website           ████████████████████  93.8%
  Entity-level      █████████████░░░░░░░  66.7%

🚩 Greenwashing flags:
  ▲ 5 Taxonomy objectives reported as 0% without explanation
  ▲ DNSH for social objectives not detailed
```

## Usage

```bash
# Run with three sample funds (Art. 6, 8, 9)
python main.py
```

## Adapting to Your Fund

Edit `main.py` to define your fund and provide disclosure responses:

```python
my_fund = FinancialProduct(
    name="My ESG Fund",
    isin="LU0000000099",
    article_classification="Article 8",
    sustainable_investment_pct=20.0,
    taxonomy_aligned_pct=5.0,
    pai_considered=True,
    promoted_characteristics=["Low carbon", "Gender equality"],
    ...
)

# Score each disclosure requirement: (status 0-3, evidence, gap)
disclosures = {
    "Binding investment elements implementing characteristics": (1, "Exclusion list only", "No quantitative minimum set"),
    ...
}
```

## Regulatory Basis

| Instrument | Content |
|-----------|---------|
| Regulation (EU) 2019/2088 | SFDR Level 1 |
| Commission Delegated Regulation (EU) 2022/1288 | RTS Level 2 (templates) |
| Commission Delegated Regulation (EU) 2023/363 | RTS amendments |
| ESMA Guidelines on fund names | ESG/sustainability terminology (Nov 2024) |
| SFDR Review consultation | Proposed category restructuring (2025+) |

## Project Structure

```
sfdr-classification/
├── main.py               # Entry point — three sample funds
├── sfdr_framework.py     # Full SFDR framework, PAI indicators, RTS templates
├── sfdr_checker.py       # Classifier, disclosure checker, reporting
└── outputs/              # Generated reports and CSV exports
```

---
*Author: Amra Gadzo · [LinkedIn](https://linkedin.com/in/amra-gadzo-98447533) · [GitHub](https://github.com/Amuritacy)*

> This tool is for regulatory awareness and disclosure quality assessment purposes. It does not constitute legal or investment advice. Classification decisions should be validated with legal counsel.
