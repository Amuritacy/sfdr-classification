"""
SFDR Classification Tool — Main Entry Point
Three sample funds: Article 6, Article 8, and Article 9.

Usage:
    python main.py

Author: Amra Gadzo | github.com/Amuritacy
"""

from sfdr_checker import (
    FinancialProduct, classify_product, assess_disclosures,
    generate_report, generate_csv, print_summary,
)


# ─── Sample Fund 1: Article 6 ─────────────────────────────────────────────────

FUND_6 = FinancialProduct(
    name="Example Global Equity Fund",
    isin="LU0000000001",
    product_type="UCITS",
    asset_manager="Example Asset Management SA",
    domicile="Luxembourg",
    article_classification="Article 6",
    has_sustainable_investments=False,
    sustainable_investment_pct=0.0,
    taxonomy_aligned_pct=0.0,
    has_reference_benchmark=True,
    benchmark_name="MSCI World Index",
    pai_considered=False,
    investment_objective="Long-term capital growth through global equity exposure",
    promoted_characteristics=[],
)

FUND_6_DISCLOSURES = {
    "Sustainability risk integration policy described":
        (3, "Sustainability risk policy published in prospectus", ""),
    "Likely impact of sustainability risks on returns disclosed":
        (2, "Narrative disclosure in pre-contractual documents", "Quantification of impact not provided"),
    "OR explanation why sustainability risks not relevant":
        (3, "N/A — sustainability risks described as relevant", ""),
    "Sustainability risk policy published on website (Art. 3)":
        (3, "Published at manager website", ""),
    "PAI consideration statement published (Art. 4) — or opt-out explanation":
        (2, "Opt-out published with explanation", "Explanation lacks detail on why PAI not considered"),
    "Remuneration policy alignment with sustainability risks (Art. 5)":
        (1, "Brief reference in remuneration policy", "Explicit sustainability risk linkage not described"),
    "No mandatory periodic template — narrative where sustainability risk materialised":
        (2, "Annual report includes sustainability risk section", "No quantitative data on materialisation"),
}

# ─── Sample Fund 2: Article 8 ─────────────────────────────────────────────────

FUND_8 = FinancialProduct(
    name="Example ESG Europe Fund",
    isin="LU0000000002",
    product_type="UCITS",
    asset_manager="Example Asset Management SA",
    domicile="Luxembourg",
    article_classification="Article 8",
    has_sustainable_investments=True,
    sustainable_investment_pct=25.0,
    taxonomy_aligned_pct=10.0,
    has_reference_benchmark=True,
    benchmark_name="MSCI Europe ESG Leaders Index",
    pai_considered=True,
    investment_objective="Capital growth with promotion of ESG characteristics",
    promoted_characteristics=["Low carbon footprint", "Gender diversity", "Board independence"],
)

FUND_8_DISCLOSURES = {
    "Environmental/social characteristics promoted — described specifically":
        (2, "Three characteristics described in prospectus", "Characteristics not measurable — no quantitative indicators"),
    "Binding investment elements implementing characteristics":
        (1, "Exclusion list referenced", "Positive ESG tilt described as 'target', not binding minimum"),
    "Proportion of sustainable investments committed (if any)":
        (2, "25% committed in prospectus", ""),
    "Proportion of taxonomy-aligned investments (if any)":
        (2, "10% taxonomy-aligned committed", ""),
    "Good governance assessment methodology described":
        (1, "Brief description of governance screening", "Methodology lacks detail; no minimum score defined"),
    "ESG data sources and providers identified":
        (2, "MSCI ESG Ratings and ISS data referenced", ""),
    "Limitations of data and methodologies described":
        (1, "Single sentence on data limitations", "Coverage gaps for small-cap and EM not discussed"),
    "PAI indicators considered at product level — or explanation of non-consideration":
        (2, "5 PAI indicators listed", "Not all 14 mandatory indicators addressed"),
    "Reference benchmark described (or explanation of absence)":
        (3, "MSCI Europe ESG Leaders described in full", ""),
    "How benchmark is consistent with characteristics explained":
        (2, "Explanation provided", "Carbon footprint alignment between fund and index not quantified"),
    "DNSH methodology described (for any sustainable investments)":
        (1, "DNSH section in prospectus", "DNSH methodology very high level — no detail on how assessed"),
    "Monitoring methodology for characteristics described":
        (1, "Quarterly review mentioned", "No description of what triggers remedial action"),
    "Correct RTS template used (Annex II or III)":
        (2, "Annex II template used (with sustainable investments)", "Some fields left blank or N/A without explanation"),
    # Periodic
    "Attainment of promoted characteristics described":
        (2, "Annual report section on ESG performance", ""),
    "Environmental/social indicators used — reported with values":
        (1, "Carbon footprint reported", "Gender diversity and board independence not reported with values"),
    "Proportion of sustainable investments reported (actual vs committed)":
        (2, "23% actual vs 25% committed — explained", ""),
    "Taxonomy-aligned proportion reported (actual vs committed)":
        (2, "8% actual vs 10% committed — reported", ""),
    "Top investments listed with sustainability information":
        (1, "Top 10 listed without sustainability data", "ESG scores not included in top holdings table"),
    "Asset allocation breakdown (sustainable / other / hedges)":
        (2, "Pie chart included in periodic report", ""),
    "PAI impact described with reference to prior period":
        (1, "Prior year not shown for all indicators", "First year report — baseline only"),
    "Correct periodic RTS template used (Annex IV or V)":
        (2, "Annex IV used", "Template partially completed"),
    # Website
    "Summary of pre-contractual disclosure published":
        (3, "Summary published on website", ""),
    "Full pre-contractual disclosure published":
        (3, "Full disclosure published", ""),
    "No-significant-harm statement included":
        (2, "DNSH statement included", "Not all 6 environmental objectives addressed"),
    "Sustainable investment objective/characteristics described":
        (2, "Described on website", ""),
    "Monitoring methodology described":
        (1, "Brief description only", ""),
    "Due diligence methodology described":
        (2, "ESG screening process described", ""),
    "Engagement policies described":
        (2, "Stewardship policy linked", ""),
    "Reference benchmark information included":
        (3, "Full benchmark description on website", ""),
    # Entity
    "Sustainability risk policy published (Art. 3)":
        (3, "Published on manager website", ""),
    "PAI entity-level statement published (Art. 4)":
        (2, "Published for reference year 2023", ""),
    "Remuneration policy alignment disclosed (Art. 5)":
        (2, "Included in remuneration policy", ""),
    "14 mandatory PAI indicators reported with values":
        (1, "11 of 14 reported", "3 indicators missing — water emissions, hazardous waste, biodiversity"),
    "At least 2 optional PAI indicators reported":
        (2, "3 optional indicators reported", ""),
    "Explanation of actions to address PAIs":
        (1, "Engagement policy referenced", "Specific actions for each PAI not described"),
}

# ─── Sample Fund 3: Article 9 ─────────────────────────────────────────────────

FUND_9 = FinancialProduct(
    name="Example Climate Transition Fund",
    isin="LU0000000003",
    product_type="UCITS",
    asset_manager="Example Asset Management SA",
    domicile="Luxembourg",
    article_classification="Article 9",
    has_sustainable_investments=True,
    sustainable_investment_pct=95.0,
    taxonomy_aligned_pct=35.0,
    has_reference_benchmark=True,
    benchmark_name="EU Paris-Aligned Benchmark (PAB)",
    pai_considered=True,
    investment_objective="Climate change mitigation through investment in companies aligned with Paris Agreement",
    promoted_characteristics=["Climate change mitigation", "Low carbon transition"],
)

FUND_9_DISCLOSURES = {
    "Sustainable investment objective designated and specific":
        (3, "Climate change mitigation objective clearly stated", ""),
    "100% of investments (excl. hedges/liquidity) designated as sustainable":
        (2, "95% designated as sustainable; 5% liquidity management", "Liquidity carve-out policy not precisely defined"),
    "OR binding minimum sustainable investment % with clear explanation":
        (3, "95% minimum binding commitment documented", ""),
    "DNSH methodology applied to ALL investments — described in detail":
        (2, "DNSH framework documented", "DNSH for social objectives not detailed; focused on environmental only"),
    "Minimum social safeguards described and applied":
        (2, "UNGC compliance screening applied", "Process for companies with UNGC violations not described"),
    "Good governance assessment methodology described":
        (2, "Governance scoring methodology described", "Minimum governance score threshold not stated"),
    "All 14 mandatory PAI indicators considered — described":
        (3, "All 14 indicators addressed in pre-contractual", ""),
    "Additional PAI indicators considered":
        (2, "4 additional indicators considered", ""),
    "Taxonomy alignment: % aligned to each environmental objective disclosed":
        (1, "Only climate mitigation % disclosed (35%)", "5 remaining objectives reported as 0% without explanation"),
    "How attainment of sustainable objective is measured — methodology":
        (2, "Carbon footprint reduction KPI defined", "Absolute emissions reduction target not set"),
    "Reference benchmark designated — or explanation of absence":
        (3, "EU PAB benchmark designated and described", ""),
    "How benchmark is consistent with objective explained":
        (3, "Detailed explanation of PAB alignment with climate objective", ""),
    "Correct RTS template used (Annex IV or V)":
        (3, "Annex IV used correctly", ""),
    # Periodic
    "Overall sustainability objective attainment reported":
        (2, "Annual climate KPI report included", "Target vs achieved not quantified for all KPIs"),
    "All investments reported as sustainable (with breakdown)":
        (2, "95% sustainable breakdown by sector", ""),
    "Taxonomy-aligned % reported per objective (actual vs committed)":
        (1, "35% taxonomy-aligned reported; only mitigation objective", "Adaptation and other objectives not reported"),
    "All 14 mandatory PAI indicators reported with prior period comparison":
        (2, "All 14 reported; one year of data only (first report)", ""),
    "Specific sustainability indicators — target vs achieved":
        (2, "Carbon footprint: target -30%, achieved -22%", "Explanation of shortfall missing"),
    "Top investments with sustainability data":
        (3, "Top 15 investments with sustainability profile", ""),
    "Asset allocation breakdown (sustainable / hedges / liquidity)":
        (3, "Full breakdown with chart", ""),
    "Engagement and stewardship actions described":
        (2, "Engagement report included", "Climate-specific engagement outcomes not reported"),
    "Correct periodic RTS template used (Annex VI or VII)":
        (3, "Annex VI used correctly", ""),
    # Website
    "Full Art. 10 website disclosure published":
        (3, "Full disclosure on website", ""),
    "Summary of pre-contractual disclosure published":
        (3, "Summary published", ""),
    "No-significant-harm statement — all 6 environmental objectives covered":
        (1, "Statement published", "Only climate mitigation objective addressed; 5 objectives missing detail"),
    "Sustainable investment objective description":
        (3, "Detailed objective description on website", ""),
    "Monitoring methodology — KPIs and measurement frequency":
        (2, "Annual monitoring described", "Intra-year monitoring not addressed"),
    "Due diligence methodology described":
        (3, "Full methodology disclosed", ""),
    "Engagement and stewardship policy described":
        (3, "Stewardship policy published", ""),
    "Reference benchmark alignment explained":
        (3, "PAB alignment explained in detail", ""),
    # Entity
    "Sustainability risk policy published (Art. 3)":
        (3, "Published on manager website", ""),
    "PAI entity-level statement — all 14 mandatory indicators (Art. 4)":
        (3, "All 14 indicators in 2023 entity-level PAI statement", ""),
    "At least 2 optional PAI indicators":
        (3, "6 optional indicators included", ""),
    "Explanation of actions taken/planned to reduce PAIs":
        (2, "Engagement and exclusion actions described", "Timeline for PAI reduction not specified"),
    "Remuneration policy alignment disclosed (Art. 5)":
        (3, "Remuneration policy explicitly links to sustainability KPIs", ""),
    "Historical comparison for PAI indicators (where 2+ years available)":
        (1, "First year of reporting — no prior year data", "Prior year data to be included in 2025 report"),
}


def main():
    print("\n" + "━" * 65)
    print("  SFDR ARTICLE 6 / 8 / 9 CLASSIFICATION TOOL")
    print("  Author: Amra Gadzo | github.com/Amuritacy")
    print("━" * 65)

    samples = [
        (
            FUND_6, FUND_6_DISCLOSURES,
            dict(has_sustainable_objective=False, promotes_e_s_characteristics=False,
                 binding_elements_present=False, good_governance_assessed=False, dnsh_applied=False),
        ),
        (
            FUND_8, FUND_8_DISCLOSURES,
            dict(has_sustainable_objective=False, promotes_e_s_characteristics=True,
                 binding_elements_present=True, good_governance_assessed=True, dnsh_applied=True),
        ),
        (
            FUND_9, FUND_9_DISCLOSURES,
            dict(has_sustainable_objective=True, promotes_e_s_characteristics=True,
                 binding_elements_present=True, good_governance_assessed=True, dnsh_applied=True),
        ),
    ]

    for product, disclosures, flags in samples:
        print(f"\n  Assessing: {product.name} ({product.article_classification})")
        classification = classify_product(product, **flags)
        disclosure = assess_disclosures(product, disclosures)
        print_summary(classification, disclosure)
        txt = generate_report(classification, disclosure)
        csv = generate_csv(classification, disclosure)
        print(f"  Report: {txt}")
        print(f"  CSV:    {csv}")

    print("\n" + "━" * 65)
    print("  Done. Check outputs/ folder for full reports.")
    print("━" * 65 + "\n")


if __name__ == "__main__":
    main()
