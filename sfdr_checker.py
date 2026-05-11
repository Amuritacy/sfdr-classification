"""
SFDR Article 6/8/9 Classifier & Disclosure Checker
Classifies financial products and scores their SFDR disclosure
completeness against RTS Level 2 requirements.

Author: Amra Gadzo | github.com/Amuritacy
"""

import csv
import os
from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Optional, Tuple

from sfdr_framework import (
    ARTICLE_CLASSIFICATIONS,
    SUSTAINABLE_INVESTMENT_CRITERIA,
    PAI_INDICATORS,
    CLASSIFICATION_QUESTIONS,
    GREENWASHING_RISKS,
    REGULATORY_UPDATES,
)


# ─── Compliance Scale ─────────────────────────────────────────────────────────

DISCLOSURE_QUALITY = {
    0: "Missing",
    1: "Inadequate",
    2: "Adequate",
    3: "Best Practice",
}


def _priority(status: int) -> str:
    if status == 0: return "Critical"
    if status == 1: return "High"
    if status == 2: return "Medium"
    return "Compliant"


# ─── Product Profile ──────────────────────────────────────────────────────────

@dataclass
class FinancialProduct:
    name: str
    isin: str
    product_type: str            # UCITS, AIF, pension product, insurance-based, etc.
    asset_manager: str
    domicile: str
    article_classification: str  # "Article 6", "Article 8", "Article 9"
    has_sustainable_investments: bool = False
    sustainable_investment_pct: float = 0.0
    taxonomy_aligned_pct: float = 0.0
    has_reference_benchmark: bool = False
    benchmark_name: str = ""
    pai_considered: bool = False
    investment_objective: str = ""
    promoted_characteristics: List[str] = field(default_factory=list)


# ─── Classification Engine ────────────────────────────────────────────────────

@dataclass
class ClassificationResult:
    product: FinancialProduct
    classification: str
    classification_rationale: str
    misclassification_risks: List[str] = field(default_factory=list)
    greenwashing_flags: List[str] = field(default_factory=list)
    downgrade_risk: str = "Low"


def classify_product(
    product: FinancialProduct,
    has_sustainable_objective: bool,
    promotes_e_s_characteristics: bool,
    binding_elements_present: bool,
    good_governance_assessed: bool,
    dnsh_applied: bool,
) -> ClassificationResult:
    """
    Apply the SFDR classification decision tree to a financial product.
    Returns the correct Article classification with rationale.
    """
    risks = []
    flags = []

    # ── Article 9 ──
    if has_sustainable_objective:
        if not dnsh_applied:
            risks.append("DNSH not applied — required for all Art. 9 investments")
            flags.append("Missing DNSH methodology — critical greenwashing risk")
        if product.sustainable_investment_pct < 100 and product.sustainable_investment_pct > 0:
            flags.append(
                f"Only {product.sustainable_investment_pct:.0f}% designated as sustainable — "
                "Art. 9 typically requires 100% (excl. hedges/liquidity)"
            )
        if not product.pai_considered:
            risks.append("PAI consideration mandatory for Art. 9 products")
        if product.taxonomy_aligned_pct == 0 and "environmental" in product.investment_objective.lower():
            flags.append("Environmental Art. 9 fund shows 0% taxonomy alignment — review required")

        downgrade = "High" if not dnsh_applied or product.sustainable_investment_pct < 70 else "Low"

        return ClassificationResult(
            product=product,
            classification="Article 9",
            classification_rationale=(
                "Product has a sustainable investment objective — Article 9 applies. "
                "All investments must pursue the sustainable objective, DNSH must be "
                "applied, and mandatory PAI indicators must be considered."
            ),
            misclassification_risks=risks,
            greenwashing_flags=flags,
            downgrade_risk=downgrade,
        )

    # ── Article 8 ──
    if promotes_e_s_characteristics and good_governance_assessed:
        if not binding_elements_present:
            risks.append(
                "No binding investment elements linked to promoted characteristics — "
                "product may not meet Art. 8 threshold (ESMA guidance)"
            )
            flags.append("Promoted characteristics appear aspirational, not binding")
        if not dnsh_applied and product.has_sustainable_investments:
            risks.append("DNSH required for any sustainable investments within Art. 8 product")
        if not product.pai_considered:
            flags.append(
                "PAI not considered at product level — disclosure must explain why not"
            )
        if product.sustainable_investment_pct == 0:
            flags.append(
                "Art. 8 without sustainable investments — verify promoted "
                "characteristics are sufficiently specific and binding"
            )

        downgrade = "Medium" if not binding_elements_present else "Low"

        return ClassificationResult(
            product=product,
            classification="Article 8",
            classification_rationale=(
                "Product promotes environmental/social characteristics and invests "
                "in companies with good governance — Article 8 applies. Binding "
                "investment elements and PAI consideration required."
            ),
            misclassification_risks=risks,
            greenwashing_flags=flags,
            downgrade_risk=downgrade,
        )

    # ── Article 6 ──
    if promotes_e_s_characteristics and not good_governance_assessed:
        risks.append(
            "Product promotes E/S characteristics but good governance not assessed — "
            "cannot qualify for Art. 8; reclassification or governance assessment needed"
        )

    return ClassificationResult(
        product=product,
        classification="Article 6",
        classification_rationale=(
            "Product does not promote environmental/social characteristics and does "
            "not have a sustainable investment objective — Article 6 applies. "
            "Sustainability risk integration disclosure required."
        ),
        misclassification_risks=risks,
        greenwashing_flags=flags,
        downgrade_risk="Low",
    )


# ─── Disclosure Checker ───────────────────────────────────────────────────────

@dataclass
class DisclosureItem:
    article: str
    disclosure_type: str      # Pre-contractual, Periodic, Website, Entity-level
    requirement: str
    status: int
    status_label: str
    evidence: str
    gap: str
    priority: str

    @property
    def score_pct(self) -> float:
        return round((self.status / 3) * 100, 1)


@dataclass
class DisclosureResult:
    article: str
    items: List[DisclosureItem] = field(default_factory=list)

    @property
    def avg_score(self) -> float:
        if not self.items:
            return 0.0
        return round(sum(i.status for i in self.items) / (len(self.items) * 3) * 100, 1)

    @property
    def critical_gaps(self) -> List[DisclosureItem]:
        return [i for i in self.items if i.priority == "Critical"]

    @property
    def by_type(self) -> Dict[str, List[DisclosureItem]]:
        result: Dict[str, List[DisclosureItem]] = {}
        for item in self.items:
            result.setdefault(item.disclosure_type, []).append(item)
        return result


# Disclosure requirements by article and type
DISCLOSURE_REQUIREMENTS: Dict[str, Dict[str, List[str]]] = {
    "Article 6": {
        "Pre-contractual": [
            "Sustainability risk integration policy described",
            "Likely impact of sustainability risks on returns disclosed",
            "OR explanation why sustainability risks not relevant",
        ],
        "Entity-level": [
            "Sustainability risk policy published on website (Art. 3)",
            "PAI consideration statement published (Art. 4) — or opt-out explanation",
            "Remuneration policy alignment with sustainability risks (Art. 5)",
        ],
        "Periodic": [
            "No mandatory periodic template — narrative where sustainability risk materialised",
        ],
    },
    "Article 8": {
        "Pre-contractual": [
            "Environmental/social characteristics promoted — described specifically",
            "Binding investment elements implementing characteristics",
            "Proportion of sustainable investments committed (if any)",
            "Proportion of taxonomy-aligned investments (if any)",
            "Good governance assessment methodology described",
            "ESG data sources and providers identified",
            "Limitations of data and methodologies described",
            "PAI indicators considered at product level — or explanation of non-consideration",
            "Reference benchmark described (or explanation of absence)",
            "How benchmark is consistent with characteristics explained",
            "DNSH methodology described (for any sustainable investments)",
            "Monitoring methodology for characteristics described",
            "Correct RTS template used (Annex II or III)",
        ],
        "Periodic": [
            "Attainment of promoted characteristics described",
            "Environmental/social indicators used — reported with values",
            "Proportion of sustainable investments reported (actual vs committed)",
            "Taxonomy-aligned proportion reported (actual vs committed)",
            "Top investments listed with sustainability information",
            "Asset allocation breakdown (sustainable / other / hedges)",
            "PAI impact described with reference to prior period",
            "Correct periodic RTS template used (Annex IV or V)",
        ],
        "Website": [
            "Summary of pre-contractual disclosure published",
            "Full pre-contractual disclosure published",
            "No-significant-harm statement included",
            "Sustainable investment objective/characteristics described",
            "Monitoring methodology described",
            "Due diligence methodology described",
            "Engagement policies described",
            "Reference benchmark information included",
        ],
        "Entity-level": [
            "Sustainability risk policy published (Art. 3)",
            "PAI entity-level statement published (Art. 4)",
            "Remuneration policy alignment disclosed (Art. 5)",
            "14 mandatory PAI indicators reported with values",
            "At least 2 optional PAI indicators reported",
            "Explanation of actions to address PAIs",
        ],
    },
    "Article 9": {
        "Pre-contractual": [
            "Sustainable investment objective designated and specific",
            "100% of investments (excl. hedges/liquidity) designated as sustainable",
            "OR binding minimum sustainable investment % with clear explanation",
            "DNSH methodology applied to ALL investments — described in detail",
            "Minimum social safeguards described and applied",
            "Good governance assessment methodology described",
            "All 14 mandatory PAI indicators considered — described",
            "Additional PAI indicators considered",
            "Taxonomy alignment: % aligned to each environmental objective disclosed",
            "How attainment of sustainable objective is measured — methodology",
            "Reference benchmark designated — or explanation of absence",
            "How benchmark is consistent with objective explained",
            "Correct RTS template used (Annex IV or V)",
        ],
        "Periodic": [
            "Overall sustainability objective attainment reported",
            "All investments reported as sustainable (with breakdown)",
            "Taxonomy-aligned % reported per objective (actual vs committed)",
            "All 14 mandatory PAI indicators reported with prior period comparison",
            "Specific sustainability indicators — target vs achieved",
            "Top investments with sustainability data",
            "Asset allocation breakdown (sustainable / hedges / liquidity)",
            "Engagement and stewardship actions described",
            "Correct periodic RTS template used (Annex VI or VII)",
        ],
        "Website": [
            "Full Art. 10 website disclosure published",
            "Summary of pre-contractual disclosure published",
            "No-significant-harm statement — all 6 environmental objectives covered",
            "Sustainable investment objective description",
            "Monitoring methodology — KPIs and measurement frequency",
            "Due diligence methodology described",
            "Engagement and stewardship policy described",
            "Reference benchmark alignment explained",
        ],
        "Entity-level": [
            "Sustainability risk policy published (Art. 3)",
            "PAI entity-level statement — all 14 mandatory indicators (Art. 4)",
            "At least 2 optional PAI indicators",
            "Explanation of actions taken/planned to reduce PAIs",
            "Remuneration policy alignment disclosed (Art. 5)",
            "Historical comparison for PAI indicators (where 2+ years available)",
        ],
    },
}


def assess_disclosures(
    product: FinancialProduct,
    responses: Dict[str, Tuple[int, str, str]],
) -> DisclosureResult:
    """
    Score product disclosures against applicable SFDR requirements.
    responses: {requirement: (status 0-3, evidence, gap)}
    """
    article = product.article_classification
    result = DisclosureResult(article=article)

    requirements_map = DISCLOSURE_REQUIREMENTS.get(article, {})

    for disclosure_type, requirements in requirements_map.items():
        for req in requirements:
            if req in responses:
                status, evidence, gap = responses[req]
            else:
                status, evidence, gap = 0, "", "Not assessed"

            item = DisclosureItem(
                article=article,
                disclosure_type=disclosure_type,
                requirement=req,
                status=status,
                status_label=DISCLOSURE_QUALITY[status],
                evidence=evidence,
                gap=gap,
                priority=_priority(status),
            )
            result.items.append(item)

    return result


# ─── Reporting ────────────────────────────────────────────────────────────────

def generate_report(
    classification: ClassificationResult,
    disclosure: DisclosureResult,
    output_dir: str = "outputs",
) -> str:
    os.makedirs(output_dir, exist_ok=True)
    p = classification.product
    safe = p.name.replace(" ", "_").lower()
    today = date.today()
    filepath = os.path.join(output_dir, f"sfdr_{safe}_{today}.txt")

    with open(filepath, "w", encoding="utf-8") as f:
        w = lambda s="": f.write(s + "\n")

        w("=" * 76)
        w("  SFDR ARTICLE CLASSIFICATION & DISCLOSURE ASSESSMENT")
        w(f"  Product:  {p.name}")
        w(f"  ISIN:     {p.isin}")
        w(f"  Manager:  {p.asset_manager}  |  Domicile: {p.domicile}")
        w(f"  Type:     {p.product_type}")
        w(f"  Date:     {today}")
        w("=" * 76)

        # Classification
        art_data = ARTICLE_CLASSIFICATIONS.get(classification.classification, {})
        w()
        w("SFDR CLASSIFICATION")
        w("─" * 76)
        w(f"  Designated:   {p.article_classification}")
        w(f"  Assessed:     {classification.classification}")

        match = p.article_classification == classification.classification
        w(f"  Status:       {'✓ Consistent' if match else '⚠ MISMATCH — REVIEW REQUIRED'}")
        w()
        w(f"  {classification.classification} — {art_data.get('label', '')}")
        w(f"  {art_data.get('description', '')}")
        w()

        # Product data
        w("PRODUCT PROFILE")
        w("─" * 76)
        w(f"  Sustainable investments:    {p.sustainable_investment_pct:.1f}%")
        w(f"  Taxonomy-aligned:           {p.taxonomy_aligned_pct:.1f}%")
        w(f"  PAI considered:             {'Yes' if p.pai_considered else 'No'}")
        w(f"  Reference benchmark:        {p.benchmark_name if p.has_reference_benchmark else 'None designated'}")
        if p.promoted_characteristics:
            w(f"  Promoted characteristics:   {', '.join(p.promoted_characteristics)}")
        w()

        # Misclassification risks
        if classification.misclassification_risks:
            w("⚠ CLASSIFICATION RISKS")
            w("─" * 76)
            for risk in classification.misclassification_risks:
                w(f"  • {risk}")
            w()

        # Greenwashing flags
        if classification.greenwashing_flags:
            w(f"🚩 GREENWASHING FLAGS  (Downgrade risk: {classification.downgrade_risk})")
            w("─" * 76)
            for flag in classification.greenwashing_flags:
                w(f"  ▲ {flag}")
            w()

        # Disclosure scores
        w("DISCLOSURE COMPLETENESS")
        w("─" * 76)
        w(f"  Overall score:  {disclosure.avg_score:.1f}%")
        w(f"  Critical gaps:  {len(disclosure.critical_gaps)}")
        w()
        w(f"  {'Disclosure Type':<30} {'Score':>7} {'Gaps':>6}")
        w("  " + "─" * 50)
        for dtype, items in disclosure.by_type.items():
            avg = round(sum(i.status for i in items) / (len(items) * 3) * 100, 1)
            gaps = sum(1 for i in items if i.status < 2)
            bar = "█" * int(avg / 5) + "░" * (20 - int(avg / 5))
            w(f"  {dtype:<30} {bar} {avg:>5.1f}% {gaps:>5}")
        w()

        # Detailed disclosure findings
        w("=" * 76)
        w("  DETAILED DISCLOSURE FINDINGS")
        w("=" * 76)
        for dtype, items in disclosure.by_type.items():
            w()
            w(f"  ▌ {dtype.upper()}")
            w("  " + "─" * 60)
            for item in items:
                icons = {0: "✗", 1: "▲", 2: "◑", 3: "✓"}
                icon = icons.get(item.status, "?")
                w(f"  {icon} [{item.status_label}] {item.requirement}")
                if item.evidence:
                    w(f"      Evidence: {item.evidence}")
                if item.gap and item.status < 3:
                    w(f"      Gap:      {item.gap}")

        # Critical gaps
        if disclosure.critical_gaps:
            w()
            w("=" * 76)
            w("  CRITICAL GAPS — IMMEDIATE ACTION REQUIRED")
            w("=" * 76)
            for i, item in enumerate(disclosure.critical_gaps, 1):
                w(f"  {i:>2}. [{item.disclosure_type}] {item.requirement}")
                if item.gap:
                    w(f"      Action: {item.gap}")
                w()

        # Applicable RTS templates
        w("=" * 76)
        w("  APPLICABLE RTS TEMPLATES")
        w("=" * 76)
        w()
        w(f"  Pre-contractual: {art_data.get('precontractual_template', 'N/A')}")
        w(f"  Periodic:        {art_data.get('periodic_template', 'N/A')}")
        w(f"  Website:         {art_data.get('website_disclosure', 'N/A')}")
        w(f"  PAI requirement: {art_data.get('pai_consideration', 'N/A')}")
        w()

        # ESMA naming guidelines reminder
        w("=" * 76)
        w("  REGULATORY UPDATES TO NOTE")
        w("=" * 76)
        for update, data in REGULATORY_UPDATES.items():
            w()
            w(f"  {update}")
            if isinstance(data, dict):
                for key, val in data.items():
                    if isinstance(val, list):
                        w(f"  {key}:")
                        for v in val[:3]:
                            w(f"    • {v}")
                    else:
                        w(f"  {key}: {val}")
        w()
        w("─" * 76)
        w("SFDR Classification Tool | github.com/Amuritacy")
        w("─" * 76)

    return filepath


def generate_csv(
    classification: ClassificationResult,
    disclosure: DisclosureResult,
    output_dir: str = "outputs",
) -> str:
    os.makedirs(output_dir, exist_ok=True)
    p = classification.product
    safe = p.name.replace(" ", "_").lower()
    filepath = os.path.join(output_dir, f"sfdr_{safe}_{date.today()}.csv")

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "Product", "ISIN", "Article Classification", "Disclosure Type",
            "Requirement", "Status (0-3)", "Status Label", "Score (%)",
            "Priority", "Evidence", "Gap",
        ])
        writer.writeheader()
        for item in disclosure.items:
            writer.writerow({
                "Product":                p.name,
                "ISIN":                   p.isin,
                "Article Classification": classification.classification,
                "Disclosure Type":        item.disclosure_type,
                "Requirement":            item.requirement,
                "Status (0-3)":           item.status,
                "Status Label":           item.status_label,
                "Score (%)":              item.score_pct,
                "Priority":               item.priority,
                "Evidence":               item.evidence,
                "Gap":                    item.gap,
            })
    return filepath


def print_summary(
    classification: ClassificationResult,
    disclosure: DisclosureResult,
) -> None:
    p = classification.product
    match = p.article_classification == classification.classification
    print("\n" + "=" * 65)
    print(f"  SFDR — {p.name}")
    print("=" * 65)
    print(f"  Designated:    {p.article_classification}")
    print(f"  Assessed:      {classification.classification}  {'✓' if match else '⚠ MISMATCH'}")
    print(f"  Downgrade risk: {classification.downgrade_risk}")
    print(f"  Disclosure:    {disclosure.avg_score:.1f}%  (critical gaps: {len(disclosure.critical_gaps)})")
    if classification.greenwashing_flags:
        print(f"\n  🚩 Greenwashing flags ({len(classification.greenwashing_flags)}):")
        for flag in classification.greenwashing_flags[:3]:
            print(f"    ▲ {flag}")
    print("=" * 65 + "\n")
