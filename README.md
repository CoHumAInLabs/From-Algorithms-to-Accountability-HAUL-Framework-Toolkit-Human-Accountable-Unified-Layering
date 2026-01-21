# HAUL Framework Exploration Toolkit

**H**uman-**A**ccountable **U**nified **L**ayering

An interactive Streamlit application for exploring and implementing the **HAUL** framework for responsible AI governance with human-in-the-loop systems.

> **The HAUL Concept:** The acronym suggests "pulling" or "hauling" AI systems toward accountability through structured human oversight and unified governance layers.

_Formerly known as: Algorithms to Accountability (A2A)_

## Overview

The HAUL Framework Toolkit provides practitioners and researchers with interactive tools to:

- 🔍 **Explore** the four core principles of the A2A framework
- 🎯 **Calculate** decision boundaries for human-in-the-loop systems
- ✅ **Assess** risk levels for AI systems requiring governance
- 📝 **Generate** customized use case implementation templates
- 📈 **Visualize** governance metrics and monitoring dashboards
- 🗺️ **Build** implementation roadmaps tailored to your organization
- ⚖️ **Check** regulatory compliance across jurisdictions
- 📚 **Access** research resources and code examples

## Features

### 1. Framework Explorer
Deep dive into the four core principles of A2A:
- **Principle 1:** Separation of Speed and Authority
- **Principle 2:** Temporal Layering of Agency
- **Principle 3:** Contextual Explainability
- **Principle 4:** Behavioral Regulation

Includes comparisons with other governance frameworks, research findings, and practical implementation guidance.

### 2. Decision Boundary Calculator
Interactive tool to define decision thresholds for:
- Auto-approve zones (high confidence)
- Human review zones (medium confidence)
- Auto-reject zones (low confidence, if permitted)

Visualizes decision zones and simulates case distribution across boundaries.

### 3. Risk Assessment Questionnaire
12-question assessment that evaluates:
- System characteristics (decision impact, reversibility)
- Operational context (decision frequency, expert availability)
- Regulatory environment

Provides risk score (0-100) and specific recommendations for A2A implementation.

### 4. Use Case Generator
Generates customized implementation templates for specific domains:
- Healthcare (ICU monitoring, diagnostics, medication)
- Banking & Finance (credit underwriting, fraud detection)
- Retail & E-commerce (dynamic pricing, recommendations)
- Insurance, HR, Legal, Manufacturing, Transportation

Each template includes:
- Principle-by-principle implementation guidance
- Code examples
- Regulatory considerations
- 12-week implementation roadmap

### 5. Metrics Dashboard
Template governance metrics dashboard with:
- Model performance tracking (confidence, accuracy, precision)
- Human oversight metrics (review volume, override rates)
- Behavioral monitoring (data drift, near-miss events)
- Compliance tracking (audit trails, explainability)

Exportable dashboard configurations for integration with your monitoring systems.

### 6. Implementation Roadmap Builder
Customizable 8-16 week implementation plan based on:
- Organization size (small, medium, large)
- AI maturity level (getting started, some systems, mature practice)
- Implementation urgency (standard, accelerated, extended)
- Team size and composition

Includes Gantt chart visualization and phase-by-phase task breakdowns.

### 7. Regulatory Compliance Checker
Compliance assessment across:
- **Jurisdictions:** US, EU, UK, Canada, Australia
- **Domains:** Healthcare, Banking, Retail, Insurance, HR, Legal
- **Regulations:** HIPAA, GDPR, ECOA/FCRA, FDA, AI Act, and more

Interactive checklist with compliance scoring and gap analysis.

### 8. Resources Hub
Access to:
- Research papers and citations (32+ references)
- Regulatory guidance (US, EU, UK, international)
- Code examples (Python implementations)
- Community information and contribution guidelines

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/himanshujoshi/A2AHILT.git
cd A2AHILT/toolkit
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Running the Toolkit

Start the Streamlit application:

```bash
streamlit run app.py
```

The toolkit will open in your default web browser at `http://localhost:8501`.

### Navigation

Use the sidebar to navigate between different tools:
- Click on any tool name to switch views
- Progress is maintained within your session
- Export features available on most tools (JSON, Markdown)

### Typical Workflow

**For Practitioners:**
1. Start with **Risk Assessment** to determine if A2A is needed
2. Use **Decision Boundary Calculator** to define system thresholds
3. Generate a **Use Case Template** for your domain
4. Build an **Implementation Roadmap** for deployment
5. Configure **Metrics Dashboard** for ongoing monitoring
6. Check **Regulatory Compliance** for your jurisdiction

**For Researchers:**
1. Explore the **Framework** to understand core principles
2. Review **Resources** for research foundations
3. Use tools to generate templates for empirical studies
4. Contribute findings back to the community

## Export Capabilities

Most tools support exporting configurations and reports:

- **JSON:** Decision boundaries, risk assessments, dashboard configs
- **Markdown:** Use case templates, roadmaps, compliance reports

These exports can be integrated into:
- Documentation systems
- Project management tools
- Monitoring dashboards
- Regulatory submissions

## Example Use Cases

### Healthcare: ICU Sepsis Monitoring
```python
# Risk Assessment: CRITICAL (85/100)
# Decision Boundaries: No auto-rejection, human review for all alerts
# Temporal Layers: Real-time monitoring → Diagnostic assessment → Planning (not applicable)
# Compliance: HIPAA, FDA PCCP
```

### Banking: Credit Underwriting
```python
# Risk Assessment: HIGH (68/100)
# Decision Boundaries: Auto-approve >0.90, Human review 0.40-0.90, No auto-reject
# Temporal Layers: Real-time screening → Diagnostic risk scoring → Planning (portfolio analysis)
# Compliance: ECOA, FCRA, Fair Lending
```

### Retail: Dynamic Pricing
```python
# Risk Assessment: MEDIUM (42/100)
# Decision Boundaries: Auto-approve >0.85, Human review 0.50-0.85, Auto-reject <0.30
# Temporal Layers: Real-time price calculation → Diagnostic margin analysis → Planning (strategy optimization)
# Compliance: State pricing laws (24 states), consumer protection
```

## Technical Architecture

The toolkit is built with:

- **Streamlit:** Interactive web application framework
- **Pandas:** Data manipulation and analysis
- **Plotly:** Interactive visualizations
- **NumPy:** Numerical computations

Key design principles:
- Session state management for navigation
- Modular function architecture (9 main views)
- Synthetic data generation for demonstrations
- Export-ready configurations

## Contributing

We welcome contributions to the HAUL Framework Toolkit:

### How to Contribute

1. **Use Case Examples:** Share your implementation story
2. **Code Improvements:** Enhance toolkit functionality
3. **Domain Templates:** Add new domain-specific templates
4. **Regulatory Mappings:** Update compliance checkers
5. **Bug Reports:** Submit issues on GitHub

### Contribution Guidelines

- Fork the repository
- Create a feature branch (`git checkout -b feature/new-domain`)
- Commit changes with clear messages
- Submit pull request with description

## Research Foundation

The A2A framework is based on research presented at AAAI 2026 Workshop on AI Governance:

**Authors:**
- Dr. Himanshu Joshi (COHUMAIN Labs, UT Austin)
- Dr. Smrite Goudhaman (Independent Researcher)

**Key Findings:**
- Human-AI combinations perform worse than best-of-either (Hedges' g = -0.23)
- Organizations with escalation protocols resolve incidents 40% faster
- Zero banks permit self-learning post-deployment (ECB 2025)
- Algorithmic pricing bills grew from 10 to 51 across 24 US states (2025)

**Citation:**
```
Joshi, H., & Goudhaman, S. (2026). From Human-Accountable Unified Layering:
A Human-in-the-Loop Governance Framework for AI Decision Systems.
AAAI 2026 Workshop on AI Governance.
```

## License

This toolkit is released under CC BY 4.0 (Creative Commons Attribution 4.0 International).

You are free to:
- Share: copy and redistribute the material
- Adapt: remix, transform, and build upon the material

Under the following terms:
- Attribution: You must give appropriate credit and indicate if changes were made

## Support

### Contact

- **Dr. Himanshu Joshi:** hj@himanshujoshi.ai
- **Dr. Smrite Goudhaman:** smritegoudhaman@gmail.com

### Feedback

We welcome feedback on:
- Framework improvements
- Toolkit feature requests
- Bug reports
- Use case contributions
- Research collaboration

Submit issues on GitHub or contact the authors directly.

## Roadmap

**Version 1.0** (Current)
- Nine interactive tools
- Three domain templates (Healthcare, Banking, Retail)
- Multi-jurisdiction compliance checker
- Export capabilities (JSON, Markdown)

**Version 1.1** (Planned)
- Additional domain templates (Insurance, HR, Legal)
- Integration with monitoring platforms (Grafana, DataDog)
- API endpoints for programmatic access
- Example Jupyter notebooks

**Version 2.0** (Future)
- Real-time data integration
- Advanced scenario simulation
- Collaborative features (team workspaces)
- Certification preparation modules

## Acknowledgments

This toolkit was developed to make the A2A framework accessible to practitioners and researchers implementing responsible AI governance systems.

Special thanks to:
- AAAI Workshop on AI Governance
- COHUMAIN Labs at UT Austin
- Early adopters and beta testers
- Open source community (Streamlit, Plotly, Pandas)

## Frequently Asked Questions

### Q: Is this toolkit free to use?
**A:** Yes, the toolkit is open source under CC BY 4.0 license.

### Q: Can I use this for commercial projects?
**A:** Yes, with attribution to the A2A framework authors.

### Q: Does this replace legal compliance advice?
**A:** No, this toolkit is for informational purposes. Consult legal counsel for regulatory compliance.

### Q: How do I deploy this internally?
**A:** The toolkit can be deployed on internal servers. See Streamlit deployment documentation.

### Q: Can I customize the templates?
**A:** Yes, all templates are exportable and customizable.

### Q: How do I report bugs?
**A:** Submit issues on GitHub or email the authors.

### Q: Is there a hosted version?
**A:** A hosted demo may be available in the future. Currently, run locally or deploy yourself.

### Q: How do I cite the toolkit?
**A:** Cite the underlying A2A framework paper (see Research Foundation section above).

---

**Built with ❤️ for responsible AI governance**

*Last updated: 2026-01-21*
