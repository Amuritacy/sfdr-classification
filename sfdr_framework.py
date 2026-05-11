"""
SFDR Framework
Regulation (EU) 2019/2088 — Sustainable Finance Disclosure Regulation
Commission Delegated Regulation (EU) 2022/1288 — RTS (Level 2)

Defines disclosure requirements for Article 6, 8, and 9 financial products.

Author: Amra Gadzo | github.com/Amuritacy
"""

# ─── Article Classifications ──────────────────────────────────────────────────

ARTICLE_CLASSIFICATIONS = {
    "Article 6": {
        "label": "No Sustainability Claim",
        "description": (
            "Financial products that do not promote environmental or social "
            "characteristics and do not have sustainable investment as their objective. "
            "Must disclose how sustainability risks are integrated (or explain why "
            "they are not relevant)."
        ),
        "legal_basis": "Art. 6 SFDR",
        "minimum_requirements": [
            "Disclose how sustainability risks are integrated in investment decisions",
            "Disclose likely impact of sustainability risks on returns",
            "OR explain why sustainability risks are not relevant",
            "Include sustainability risk disclosure in pre-contractual documents",
        ],
        "what_it_cannot_claim": [
            "Cannot promote environmental or social characteristics",
            "Cannot claim to pursue sustainable investment objective",
            "Cannot use ESG/green/sustainable branding without reclassification",
        ],
        "precontractual_template": "No standardised template — narrative disclosure",
        "periodic_template": "No standardised template — narrative disclosure",
        "website_disclosure": "Sustainability risk policy (entity level, Art. 3)",
        "pai_consideration": "Optional — must disclose whether PAI considered or not",
    },

    "Article 8": {
        "label": "ESG Characteristics Promoted",
        "description": (
            "Financial products that promote environmental and/or social characteristics "
            "and invest in companies with good governance practices. May also include "
            "a proportion of sustainable investments."
        ),
        "legal_basis": "Art. 8 SFDR + Art. 8 RTS (Annex II/III)",
        "minimum_requirements": [
            "Disclose which environmental/social characteristics are promoted",
            "Explain how those characteristics are attained",
            "Describe binding elements of investment strategy",
            "Disclose proportion of sustainable investments (if any)",
            "Apply good governance assessment to all investee companies",
            "Describe indicators used to measure characteristics",
            "Disclose reference benchmark (if applicable) and its alignment",
            "Explain data sources and processing",
            "Describe limitations to methodologies and data",
            "Apply Do No Significant Harm (DNSH) to sustainable investments",
            "Consider Principal Adverse Impacts (PAI) at product level",
        ],
        "binding_elements": [
            "Investment restrictions/exclusions tied to promoted characteristics",
            "Minimum proportion committed to characteristics (binding, not aspirational)",
            "ESG scoring / screening methodology applied consistently",
        ],
        "subcategories": {
            "Art. 8 without sustainable investments": {
                "sustainable_investment_min": "0%",
                "description": "Promotes E/S characteristics but makes no sustainable investments",
            },
            "Art. 8 with sustainable investments": {
                "sustainable_investment_min": ">0% (binding commitment)",
                "description": "Promotes E/S characteristics AND commits a defined proportion to sustainable investments",
            },
            "Art. 8 with taxonomy-aligned investments": {
                "taxonomy_aligned_min": ">0% (binding commitment)",
                "description": "Promotes characteristics and commits a proportion to EU Taxonomy-aligned investments",
            },
        },
        "precontractual_template": "Annex II (with sustainable investments) or Annex III (without)",
        "periodic_template": "Annex IV (with) or Annex V (without)",
        "website_disclosure": "Art. 10 website disclosure (summary + full disclosure)",
        "pai_consideration": "Must consider PAI at product level; disclose indicators used",
    },

    "Article 9": {
        "label": "Sustainable Investment Objective",
        "description": (
            "Financial products that have sustainable investment as their objective. "
            "The product must designate a specific environmental or social objective "
            "and all investments must pursue that objective (with limited exceptions "
            "for hedging and liquidity). Subject to the most demanding disclosure requirements."
        ),
        "legal_basis": "Art. 9 SFDR + Art. 9 RTS (Annex IV/V)",
        "minimum_requirements": [
            "Designate a specific sustainable investment objective",
            "All investments must pursue the sustainable investment objective",
            "Apply Do No Significant Harm (DNSH) to ALL investments",
            "Apply minimum social safeguards to ALL investments",
            "Disclose proportion of sustainable investments (typically 100% excl. hedges/liquidity)",
            "Consider Principal Adverse Impacts at product level (mandatory)",
            "Disclose reference index (if designated as reference benchmark)",
            "Explain how designated index is consistent with sustainable objective",
            "Explain why no index is available (if no benchmark designated)",
            "Taxonomy alignment: disclose proportion aligned to each Taxonomy objective",
            "Explain how attainment of sustainable objective is monitored",
        ],
        "what_qualifies": [
            "Sustainable investment = economic activity contributing to environmental or social objective",
            "DNSH criterion met across all 6 EU Taxonomy environmental objectives",
            "Investee companies follow good governance practices (UNGC, OECD Guidelines)",
        ],
        "subcategories": {
            "Art. 9 — Environmental objective": {
                "description": "Specific environmental objective (e.g. climate mitigation, biodiversity)",
                "taxonomy_disclosure": "Required — minimum taxonomy-aligned %",
            },
            "Art. 9 — Social objective": {
                "description": "Specific social objective (e.g. affordable housing, financial inclusion)",
                "taxonomy_disclosure": "Not applicable to social objectives",
            },
            "Art. 9 — Climate benchmark (Paris-Aligned / CTB)": {
                "description": "Uses EU Climate Transition Benchmark or EU Paris-Aligned Benchmark",
                "taxonomy_disclosure": "Required by benchmark regulation",
            },
        },
        "precontractual_template": "Annex IV (environmental) or Annex V (other)",
        "periodic_template": "Annex VI (environmental) or Annex VII (other)",
        "website_disclosure": "Art. 10 website disclosure (full and summary)",
        "pai_consideration": "Mandatory — all 14 mandatory PAI indicators must be considered",
    },
}

# ─── Sustainable Investment Definition (Art. 2(17)) ──────────────────────────

SUSTAINABLE_INVESTMENT_CRITERIA = {
    "Positive Contribution": {
        "description": "Investment in an economic activity that contributes to an "
                       "environmental or social objective",
        "environmental_objectives": [
            "Climate change mitigation",
            "Climate change adaptation",
            "Sustainable use and protection of water and marine resources",
            "Transition to a circular economy",
            "Pollution prevention and control",
            "Protection and restoration of biodiversity and ecosystems",
        ],
        "social_objectives": [
            "Tackling inequality",
            "Fostering social cohesion",
            "Social integration",
            "Labour relations",
            "Investment in human capital or economically/socially disadvantaged communities",
        ],
    },
    "Do No Significant Harm (DNSH)": {
        "description": "Investment must not significantly harm any of the environmental "
                       "or social objectives",
        "assessment_required_for": [
            "Climate change mitigation",
            "Climate change adaptation",
            "Water and marine resources",
            "Circular economy",
            "Pollution prevention",
            "Biodiversity and ecosystems",
        ],
        "common_dnsh_indicators": [
            "GHG emissions intensity",
            "Carbon footprint",
            "Exposure to fossil fuels",
            "Water consumption",
            "Hazardous waste ratio",
            "Biodiversity-sensitive area activities",
            "Anti-corruption violations",
            "UN Global Compact violations",
        ],
    },
    "Good Governance": {
        "description": "Investee companies must follow good governance practices",
        "indicators": [
            "Sound management structures",
            "Employee relations",
            "Remuneration of staff",
            "Tax compliance",
            "Anti-corruption and anti-bribery policies",
            "Alignment with OECD Guidelines for Multinational Enterprises",
            "UN Global Compact compliance",
        ],
    },
}

# ─── Principal Adverse Impact (PAI) Indicators ───────────────────────────────

PAI_INDICATORS = {
    "Mandatory — Climate & Environment (Indicators 1–7)": {
        1:  ("GHG emissions", "tCO2eq", "Scope 1, 2, 3 weighted by investment"),
        2:  ("Carbon footprint", "tCO2eq / €M invested", "Scope 1+2 / enterprise value incl. cash"),
        3:  ("GHG intensity of investee companies", "tCO2eq / €M revenue", "Scope 1+2 / revenue"),
        4:  ("Exposure to companies in fossil fuel sector", "%", "Share of investments in fossil fuels"),
        5:  ("Share of non-renewable energy consumption", "%", "Non-renewable / total energy"),
        6:  ("Energy consumption intensity per sector", "MWh / €M revenue", "By high-impact sector"),
        7:  ("Activities negatively affecting biodiversity-sensitive areas", "%", "Share of investments"),
    },
    "Mandatory — Social (Indicators 8–14)": {
        8:  ("Emissions to water", "tonnes", "Weighted average"),
        9:  ("Hazardous waste and radioactive waste ratio", "tonnes / €M revenue", "Weighted average"),
        10: ("Violations of UNGC / OECD Guidelines", "%", "Share of investments in violating companies"),
        11: ("Lack of UNGC / OECD compliance processes", "%", "Share without compliance processes"),
        12: ("Unadjusted gender pay gap", "%", "Weighted average"),
        13: ("Board gender diversity", "%", "Female board members, weighted average"),
        14: ("Exposure to controversial weapons", "%", "Anti-personnel mines, cluster munitions etc."),
    },
    "Optional — Additional Indicators (18 environmental, 17 social)": {
        "E1":  "Real estate assets — energy efficiency certificate classes",
        "E2":  "Real estate — weighted average energy efficiency",
        "E3":  "Exposure to energy efficiency investments",
        "E4":  "Exposure to activities in Arctic area",
        "E5":  "Deforestation activities",
        "S1":  "Non-decent work violations",
        "S2":  "Insufficient whistleblower protection",
        "S3":  "Number of identified cases of severe human rights issues",
        "S4":  "Lack of anti-corruption / anti-bribery policy",
        "S5":  "Countries subject to tax haven classification",
    },
}

# ─── RTS Disclosure Templates (Level 2) ──────────────────────────────────────

RTS_TEMPLATES = {
    "Annex II":  "Art. 8 pre-contractual — with sustainable investments",
    "Annex III": "Art. 8 pre-contractual — without sustainable investments",
    "Annex IV":  "Art. 9 pre-contractual — environmental objective",
    "Annex V":   "Art. 9 pre-contractual — other (social/governance) objective",
    "Annex VI":  "Art. 8 periodic — with sustainable investments",
    "Annex VII": "Art. 8 periodic — without sustainable investments",
    "Annex VIII":"Art. 9 periodic — environmental objective",
    "Annex IX":  "Art. 9 periodic — other objective",
}

# ─── Classification Decision Tree ────────────────────────────────────────────

CLASSIFICATION_QUESTIONS = [
    {
        "id": "Q1",
        "question": "Does the product have sustainable investment as its PRIMARY objective?",
        "yes_path": "Article 9",
        "no_path": "Q2",
        "guidance": (
            "A sustainable investment objective means the fund specifically aims to "
            "generate positive environmental or social outcomes. All (or substantially all) "
            "investments must pursue this objective."
        ),
    },
    {
        "id": "Q2",
        "question": "Does the product promote environmental and/or social characteristics?",
        "yes_path": "Q3",
        "no_path": "Article 6",
        "guidance": (
            "'Promote' means the product is marketed using E/S characteristics as a key "
            "feature. Merely considering ESG risks in the investment process does not constitute "
            "promotion — there must be binding elements linked to the characteristics."
        ),
    },
    {
        "id": "Q3",
        "question": "Does the product invest in companies with good governance practices?",
        "yes_path": "Article 8",
        "no_path": "Article 6",
        "guidance": (
            "Good governance is a requirement for all Article 8 products. This means "
            "the product must assess and confirm investee company governance quality "
            "(sound management, employee relations, tax compliance, anti-corruption)."
        ),
    },
]

# ─── Greenwashing Risk Indicators ────────────────────────────────────────────

GREENWASHING_RISKS = {
    "Article 8 Risks": [
        "Promoted characteristics are vague or aspirational, not binding",
        "ESG screening applies to only a small portion of the portfolio",
        "Minimum proportion of sustainable investments is not enforceable",
        "Sustainability label in product name not reflected in portfolio construction",
        "DNSH methodology is superficial or uses inadequate proxies",
        "Good governance assessment applied only at initial screening, not ongoing",
        "PAI indicators considered but not integrated into investment decisions",
        "Reference benchmark has no ESG alignment despite product's ESG claims",
    ],
    "Article 9 Risks": [
        "Sustainable investment objective defined so broadly that almost any investment qualifies",
        "DNSH applied inconsistently or to a subset of investments only",
        "Sustainable investments % includes investments that don't meet Art. 2(17) definition",
        "No credible methodology for measuring attainment of the stated objective",
        "EU Taxonomy disclosure shows 0% taxonomy alignment despite 'green' label",
        "Product uses Paris-Aligned label without qualifying PAB/CTB benchmark",
        "Downgrade from Art. 9 to Art. 8 due to taxonomy alignment inability",
    ],
    "Regulatory Scrutiny Areas": [
        "ESMA Guidelines on fund names using ESG/sustainability-related terms (Nov 2024)",
        "ESMA Common Supervisory Action on SFDR disclosures",
        "National regulator supervisory letters on Art. 8/9 classification quality",
        "ECB/EBA expectations on greenwashing risk management",
    ],
}

# ─── Key Regulatory Updates ───────────────────────────────────────────────────

REGULATORY_UPDATES = {
    "ESMA Fund Naming Guidelines (Nov 2024)": {
        "applies_from": "21 May 2025 (new funds); 21 Nov 2025 (existing funds)",
        "key_rules": [
            "Funds using 'ESG' or sustainability terms must apply 80% minimum investment threshold",
            "'Sustainable' / 'Sustainability' / 'Impact' terms require 80% sustainable investments",
            "Paris-aligned / Transition terms require at least 50% aligned investments",
            "Exclusion of most fossil fuel companies, controversial weapons always required",
            "Applies regardless of SFDR article classification",
        ],
    },
    "SFDR Review (Consultation 2023–2024)": {
        "status": "European Commission consultation closed; legislative proposal expected 2025",
        "proposed_changes": [
            "Replace Art. 6/8/9 with new product categories ('Sustainable', 'Transition', 'ESG collection')",
            "Minimum criteria for each category defined in legislation (not self-classification)",
            "Stronger baseline sustainability requirements for all financial products",
            "Simplified and more comparable disclosures",
            "Better integration with EU Taxonomy",
        ],
    },
    "RTS Level 2 Amendments": {
        "status": "Commission Delegated Regulation (EU) 2023/363 — minor amendments in force",
        "key_changes": [
            "Clarifications on taxonomy-aligned investment disclosure",
            "Updated templates for periodic reports",
            "Guidance on sovereign bond treatment",
        ],
    },
}
