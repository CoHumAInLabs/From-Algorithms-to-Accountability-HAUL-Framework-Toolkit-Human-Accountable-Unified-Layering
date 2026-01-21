"""
HAUL Framework Exploration Toolkit
Interactive tool for exploring and implementing the Human-Accountable Unified Layering framework
(Formerly: Human-Accountable Unified Layering / A2A)
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import json

# Page configuration
st.set_page_config(
    page_title="HAUL Framework Toolkit",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .principle-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
        border-left: 5px solid #1f77b4;
    }
    .metric-card {
        background-color: #e8f4f8;
        padding: 1rem;
        border-radius: 8px;
        margin: 0.5rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = 'home'

# Sidebar navigation
st.sidebar.title("🏗️ HAUL Toolkit Navigation")
st.sidebar.markdown("---")

pages = {
    "🏠 Home": "home",
    "📊 Framework Explorer": "framework",
    "🎯 Decision Boundary Calculator": "decision_boundary",
    "✅ Risk Assessment": "risk_assessment",
    "📝 Use Case Generator": "use_case",
    "📈 Metrics Dashboard": "metrics",
    "🗺️ Implementation Roadmap": "roadmap",
    "⚖️ Regulatory Compliance": "compliance",
    "📚 Resources": "resources"
}

for page_name, page_key in pages.items():
    if st.sidebar.button(page_name, key=f"btn_{page_key}", use_container_width=True):
        st.session_state.page = page_key

st.sidebar.markdown("---")
st.sidebar.info(
    "**HAUL Framework**\n\n"
    "Human-Accountable Unified Layering\n"
    "Pulling AI systems toward accountability\n\n"
    "📧 Contact: hj@himanshujoshi.ai"
)

# Main content routing
def show_home():
    st.markdown('<h1 class="main-header">HAUL Framework Toolkit</h1>', unsafe_allow_html=True)
    st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666; margin-top: -1rem;">Human-Accountable Unified Layering</p>', unsafe_allow_html=True)

    st.markdown("""
    ### Welcome to the Interactive HAUL Exploration Toolkit

    This toolkit helps you explore, understand, and implement the **HAUL (Human-Accountable Unified Layering)**
    framework for responsible AI governance with human-in-the-loop systems.

    **HAUL** represents the concept of "pulling" AI systems toward accountability through structured human oversight.
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Core Principles", "4", "Separation, Layering, Explainability, Regulation")
    with col2:
        st.metric("Implementation Phases", "4", "12-week deployment timeline")
    with col3:
        st.metric("Domain Examples", "3", "Healthcare, Banking, Retail")

    st.markdown("---")

    st.markdown("### 🎯 Framework Overview")

    principles = [
        {
            "title": "Principle 1: Separation of Speed and Authority",
            "description": "AI optimizes for speed (monitoring, detection), humans retain decision authority",
            "example": "AI flags suspicious transactions, humans approve/deny actions"
        },
        {
            "title": "Principle 2: Temporal Layering of Agency",
            "description": "Three operational layers: Real-Time (monitoring), Diagnostic (risk scoring), Planning (scenario analysis)",
            "example": "Real-time alerts → Diagnostic recommendations → Planning optimization"
        },
        {
            "title": "Principle 3: Contextual Explainability",
            "description": "Domain-specific explanations aligned with user mental models, not just technical transparency",
            "example": "Clinical reasoning for doctors, credit factors for loan officers"
        },
        {
            "title": "Principle 4: Behavioral Regulation",
            "description": "Monitor leading indicators (near-misses, drift) rather than only lagging indicators",
            "example": "Track model confidence degradation before errors occur"
        }
    ]

    for i, principle in enumerate(principles):
        st.markdown(f"""
        <div class="principle-card">
            <h4>{principle['title']}</h4>
            <p><strong>Description:</strong> {principle['description']}</p>
            <p><strong>Example:</strong> {principle['example']}</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### 🚀 Get Started")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        **For Practitioners:**
        - 📊 Explore the framework principles
        - 🎯 Use the Decision Boundary Calculator
        - ✅ Complete the Risk Assessment
        - 📝 Generate use case templates
        """)

    with col2:
        st.markdown("""
        **For Researchers:**
        - 📈 Review implementation metrics
        - 🗺️ Build deployment roadmaps
        - ⚖️ Check regulatory compliance
        - 📚 Access research resources
        """)

def show_framework():
    st.title("📊 Framework Explorer")

    tab1, tab2, tab3, tab4 = st.tabs([
        "Core Principles",
        "Temporal Layers",
        "Comparison",
        "Key Findings"
    ])

    with tab1:
        st.header("Four Core Principles")

        principle_choice = st.selectbox(
            "Select a principle to explore:",
            [
                "Principle 1: Separation of Speed and Authority",
                "Principle 2: Temporal Layering of Agency",
                "Principle 3: Contextual Explainability",
                "Principle 4: Behavioral Regulation"
            ]
        )

        if "Principle 1" in principle_choice:
            st.markdown("""
            ### Separation of Speed and Authority

            **Core Concept:** AI systems handle speed optimization while humans retain decision authority.

            **Key Patterns:**
            - AI monitors and detects patterns (24/7 surveillance)
            - Humans make final decisions (approval/rejection)
            - Clear escalation protocols

            **Implementation Example:**
            ```python
            class SpeedAuthoritySystem:
                def __init__(self):
                    self.ai_monitor = AIMonitor()
                    self.human_authority = HumanDecisionLayer()

                def process_event(self, event):
                    # AI handles speed (monitoring)
                    risk_score = self.ai_monitor.assess_risk(event)
                    recommendation = self.ai_monitor.recommend_action(event)

                    # Human retains authority (decision)
                    decision = self.human_authority.decide(
                        event=event,
                        ai_recommendation=recommendation,
                        risk_score=risk_score
                    )

                    return decision
            ```

            **Benefits:**
            - Prevents runaway automation
            - Maintains human oversight
            - 40% faster incident resolution with escalation protocols
            """)

        elif "Principle 2" in principle_choice:
            st.markdown("""
            ### Temporal Layering of Agency

            **Three Operational Layers:**

            1. **Real-Time Layer** (milliseconds to seconds)
               - Monitoring and alerting only
               - No execution authority
               - 24/7 surveillance

            2. **Diagnostic Layer** (seconds to minutes)
               - Risk scoring and recommendations
               - Pattern analysis
               - Confidence intervals

            3. **Planning Layer** (minutes to hours)
               - Scenario exploration
               - What-if analysis
               - Strategic optimization

            **Time-Bound Decision Framework:**
            - Immediate alerts → Diagnostic assessment → Strategic planning
            - Each layer has distinct authority boundaries
            - Clear handoff protocols between layers
            """)

            # Visualization
            fig = go.Figure()

            layers = ['Real-Time', 'Diagnostic', 'Planning']
            timeframes = ['<1 second', '1-60 seconds', '60+ seconds']
            authority = ['Alert Only', 'Recommend', 'Optimize']

            fig.add_trace(go.Bar(
                x=layers,
                y=[1, 60, 3600],
                text=timeframes,
                textposition='auto',
                marker_color=['#ff6b6b', '#feca57', '#48dbfb']
            ))

            fig.update_layout(
                title="Temporal Layers by Response Time",
                xaxis_title="Layer",
                yaxis_title="Time (seconds, log scale)",
                yaxis_type="log",
                height=400
            )

            st.plotly_chart(fig, use_container_width=True)

        elif "Principle 3" in principle_choice:
            st.markdown("""
            ### Contextual Explainability

            **Core Concept:** Explanations should match domain-specific mental models, not just technical transparency.

            **Domain-Specific Approaches:**

            | Domain | User Role | Explanation Focus |
            |--------|-----------|-------------------|
            | Healthcare | Clinician | Clinical reasoning, evidence-based guidelines |
            | Banking | Loan Officer | Credit factors, fair lending compliance |
            | Retail | Pricing Manager | Market dynamics, competitive positioning |

            **Example: Healthcare**
            ```python
            def generate_clinical_explanation(patient_data, prediction):
                # Not: "Neural network layer 3 activated with 0.87 confidence"
                # Instead:
                return {
                    'primary_factors': [
                        'Elevated lactate (4.2 mmol/L) - indicator of tissue hypoxia',
                        'Rising WBC count (18K) - suggests infection',
                        'Decreasing BP trend - early septic shock'
                    ],
                    'clinical_reasoning': 'Pattern consistent with early sepsis',
                    'recommended_action': 'Consider SIRS criteria evaluation',
                    'confidence_interval': '82-94% (conformal prediction)'
                }
            ```

            **Why This Matters:**
            - Technical transparency ≠ Actionable insight
            - Domain experts need domain language
            - Builds trust through familiar reasoning patterns
            """)

        else:  # Principle 4
            st.markdown("""
            ### Behavioral Regulation

            **Core Concept:** Monitor leading indicators (near-misses, drift) before failures occur.

            **Leading vs. Lagging Indicators:**

            **Leading Indicators** (Preventive):
            - Model confidence degradation
            - Data drift detection
            - Near-miss events
            - Escalation frequency changes
            - Human override patterns

            **Lagging Indicators** (Reactive):
            - Accuracy metrics
            - Error rates
            - Compliance violations
            - Customer complaints

            **Monitoring Framework:**
            ```python
            class BehavioralMonitor:
                def monitor_leading_indicators(self):
                    metrics = {
                        'confidence_drift': self.detect_confidence_drift(),
                        'data_drift': self.detect_data_drift(),
                        'near_misses': self.count_near_misses(),
                        'override_rate': self.calculate_override_rate()
                    }

                    if any(self.exceeds_threshold(m) for m in metrics.values()):
                        self.trigger_preventive_review()

                    return metrics
            ```

            **Benefits:**
            - Prevent failures before they occur
            - Proactive governance
            - Reduced regulatory risk
            """)

    with tab2:
        st.header("Temporal Layers Deep Dive")

        layer_choice = st.radio(
            "Select layer to explore:",
            ["Real-Time Layer", "Diagnostic Layer", "Planning Layer"]
        )

        if layer_choice == "Real-Time Layer":
            st.markdown("""
            ### Real-Time Layer: Monitoring & Alerting

            **Timeframe:** Milliseconds to seconds
            **Authority:** Alert only, no execution
            **Operation:** 24/7 continuous monitoring

            **Responsibilities:**
            - Pattern detection
            - Anomaly identification
            - Threshold monitoring
            - Alert generation

            **Example: ICU Sepsis Detection**
            ```python
            class RealTimeMonitor:
                def __init__(self):
                    self.alert_threshold = 0.8

                def monitor_patient_vitals(self, vital_stream):
                    for vital_reading in vital_stream:
                        risk_score = self.calculate_sepsis_risk(vital_reading)

                        if risk_score > self.alert_threshold:
                            self.send_alert_to_clinician({
                                'patient_id': vital_reading.patient_id,
                                'risk_score': risk_score,
                                'alert_level': 'HIGH',
                                'timestamp': datetime.now(),
                                'next_step': 'DIAGNOSTIC_REVIEW'
                            })

                        # NO EXECUTION - only alerting
            ```
            """)

        elif layer_choice == "Diagnostic Layer":
            st.markdown("""
            ### Diagnostic Layer: Risk Scoring & Recommendations

            **Timeframe:** Seconds to minutes
            **Authority:** Recommend, not execute
            **Operation:** On-demand analysis

            **Responsibilities:**
            - Risk quantification
            - Confidence intervals
            - Evidence synthesis
            - Action recommendations

            **Example: Credit Risk Assessment**
            ```python
            class DiagnosticAssessment:
                def assess_credit_application(self, application):
                    # Risk scoring with uncertainty quantification
                    base_score = self.calculate_credit_score(application)
                    confidence_interval = self.conformal_prediction(application)

                    # Synthesize evidence
                    evidence = {
                        'credit_history': self.analyze_credit_history(application),
                        'income_stability': self.assess_income(application),
                        'debt_to_income': self.calculate_dti(application)
                    }

                    # Generate recommendation
                    recommendation = {
                        'score': base_score,
                        'confidence': confidence_interval,
                        'evidence': evidence,
                        'suggested_action': self.suggest_action(base_score),
                        'requires_human_review': base_score in range(600, 680)
                    }

                    return recommendation  # Recommend, not execute
            ```
            """)

        else:  # Planning Layer
            st.markdown("""
            ### Planning Layer: Scenario Exploration & Optimization

            **Timeframe:** Minutes to hours
            **Authority:** Optimize scenarios, not execute
            **Operation:** Strategic analysis

            **Responsibilities:**
            - What-if scenario generation
            - Long-term optimization
            - Policy simulation
            - Strategic planning support

            **Example: Dynamic Pricing Strategy**
            ```python
            class PlanningLayer:
                def explore_pricing_scenarios(self, product_catalog, constraints):
                    scenarios = []

                    # Generate multiple pricing scenarios
                    for scenario_config in self.generate_scenarios():
                        forecast = {
                            'revenue': self.forecast_revenue(scenario_config),
                            'market_share': self.estimate_market_share(scenario_config),
                            'competitive_response': self.simulate_competition(scenario_config),
                            'compliance_risk': self.assess_compliance(scenario_config)
                        }

                        scenarios.append({
                            'config': scenario_config,
                            'forecast': forecast,
                            'tradeoffs': self.analyze_tradeoffs(forecast)
                        })

                    # Present options to human decision-maker
                    return {
                        'scenarios': scenarios,
                        'recommendation': self.rank_scenarios(scenarios),
                        'decision_required': 'HUMAN_STRATEGIC_CHOICE'
                    }
            ```
            """)

    with tab3:
        st.header("Framework Comparison")

        st.markdown("""
        ### A2A vs. Other Governance Frameworks

        Compare the A2A framework with other AI governance approaches:
        """)

        comparison_data = {
            'Framework': ['A2A', 'RLHF', 'Constitutional AI', 'RAI Principles', 'HITL (Traditional)'],
            'Speed-Authority Separation': ['✓ Explicit', '✗ Merged', '✗ Merged', '○ Implicit', '○ Partial'],
            'Temporal Layering': ['✓ 3 Layers', '✗ Single', '✗ Single', '✗ Not specified', '○ Binary'],
            'Contextual Explainability': ['✓ Domain-specific', '○ Generic', '✓ Values-based', '○ High-level', '○ Technical'],
            'Behavioral Regulation': ['✓ Leading indicators', '✗ Reward-based', '✗ Rule-based', '○ Audit-based', '○ Error-based'],
            'Regulatory Alignment': ['✓ High', '○ Medium', '○ Medium', '✓ High', '○ Medium'],
            'Implementation Specificity': ['✓ Detailed', '○ Medium', '○ Medium', '✗ Abstract', '○ Medium']
        }

        df = pd.DataFrame(comparison_data)

        st.dataframe(df, use_container_width=True, hide_index=True)

        st.markdown("""
        **Legend:**
        - ✓ = Strong support/implementation
        - ○ = Partial support/implicit
        - ✗ = Not addressed/not applicable

        **Key Differentiators:**
        1. **Explicit Separation:** A2A clearly separates AI speed from human authority
        2. **Temporal Structure:** Three distinct operational layers with time-bound responsibilities
        3. **Domain Alignment:** Explanations tailored to professional mental models
        4. **Preventive Monitoring:** Focus on leading indicators, not just error correction
        """)

    with tab4:
        st.header("Key Research Findings")

        st.markdown("""
        ### Evidence Base for HAUL Framework

        The framework is grounded in recent empirical research:
        """)

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("""
            #### Human-AI Collaboration Research

            **Finding:** Human-AI combinations perform worse than best-of-either
            **Effect Size:** Hedges' g = -0.23
            **Implication:** Simple AI assistance doesn't improve decisions

            ---

            #### Incident Response

            **Finding:** Organizations with escalation protocols resolve incidents 40% faster
            **Source:** Industry benchmarking
            **Implication:** Clear authority boundaries improve outcomes

            ---

            #### Banking Regulation

            **Finding:** Zero banks permit self-learning model updates post-deployment
            **Source:** ECB 2025 survey
            **Implication:** Need for governance frameworks that support adaptation
            """)

        with col2:
            st.markdown("""
            #### Regulatory Landscape

            **Finding:** Algorithmic pricing bills grew from 10 to 51 across 24 US states
            **Year:** 2025
            **Implication:** Increasing regulatory scrutiny of AI systems

            ---

            #### FDA Medical Device Regulation

            **Development:** Predetermined Change Control Plans (PCCP)
            **Purpose:** Enable continuous learning with regulatory oversight
            **Alignment:** Supports A2A behavioral regulation principles

            ---

            #### Explainability Research

            **Finding:** Technical transparency ≠ Actionable insight
            **Implication:** Need domain-specific explanation strategies
            """)

        st.markdown("---")

        st.info("""
        **📚 Full References:** See the framework documentation for complete citations
        to 32+ research papers supporting these findings.
        """)

def show_decision_boundary():
    st.title("🎯 Decision Boundary Calculator")

    st.markdown("""
    This tool helps you define decision boundaries for human-in-the-loop systems based on the A2A framework.
    Set thresholds for automatic, human-review, and rejection zones.
    """)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Configuration")

        domain = st.selectbox(
            "Select Domain:",
            ["Healthcare (Sepsis Detection)", "Banking (Credit Approval)", "Retail (Dynamic Pricing)"]
        )

        st.markdown("### Decision Thresholds")

        auto_approve_threshold = st.slider(
            "Auto-Approve Threshold (high confidence)",
            min_value=0.0,
            max_value=1.0,
            value=0.90,
            step=0.05,
            help="Cases with confidence above this threshold can be auto-approved"
        )

        human_review_lower = st.slider(
            "Human Review Lower Bound",
            min_value=0.0,
            max_value=1.0,
            value=0.40,
            step=0.05,
            help="Cases below this require human review before rejection"
        )

        human_review_upper = st.slider(
            "Human Review Upper Bound",
            min_value=0.0,
            max_value=1.0,
            value=0.85,
            step=0.05,
            help="Cases above this but below auto-approve require human review"
        )

        auto_reject_threshold = st.slider(
            "Auto-Reject Threshold (very low confidence)",
            min_value=0.0,
            max_value=1.0,
            value=0.20,
            step=0.05,
            help="Cases below this can be auto-rejected (if permitted)"
        )

        allow_auto_reject = st.checkbox(
            "Allow automatic rejection",
            value=False,
            help="Enable auto-rejection for very low confidence cases"
        )

    with col2:
        st.subheader("Decision Zones Visualization")

        # Create decision boundary visualization
        fig = go.Figure()

        # Define zones
        zones = []
        colors = []
        labels = []

        if allow_auto_reject:
            zones.append((0, auto_reject_threshold))
            colors.append('#ff6b6b')
            labels.append('Auto-Reject')

        zones.append((auto_reject_threshold if allow_auto_reject else 0, human_review_lower))
        colors.append('#feca57')
        labels.append('Human Review (Low)')

        zones.append((human_review_lower, human_review_upper))
        colors.append('#48dbfb')
        labels.append('Human Review (Medium)')

        zones.append((human_review_upper, auto_approve_threshold))
        colors.append('#1dd1a1')
        labels.append('Human Review (High)')

        zones.append((auto_approve_threshold, 1.0))
        colors.append('#5f27cd')
        labels.append('Auto-Approve')

        # Create stacked bar
        for (low, high), color, label in zip(zones, colors, labels):
            fig.add_trace(go.Bar(
                x=[high - low],
                y=['Decision Boundary'],
                orientation='h',
                name=label,
                marker_color=color,
                text=f"{label}<br>{low:.2f} - {high:.2f}",
                textposition='inside',
                hovertemplate=f"<b>{label}</b><br>Range: {low:.2f} - {high:.2f}<extra></extra>"
            ))

        fig.update_layout(
            barmode='stack',
            xaxis_title="Confidence Score",
            height=200,
            showlegend=True,
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
            margin=dict(l=20, r=20, t=60, b=20)
        )

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Decision Zone Summary")

        total_auto = (1.0 - auto_approve_threshold) + (auto_reject_threshold if allow_auto_reject else 0)
        human_review_pct = 1.0 - total_auto

        metric_col1, metric_col2 = st.columns(2)
        with metric_col1:
            st.metric("Automated Decisions", f"{total_auto*100:.1f}%")
        with metric_col2:
            st.metric("Human Review Required", f"{human_review_pct*100:.1f}%")

    st.markdown("---")

    st.subheader("Sample Case Distribution")

    # Simulate case distribution
    import numpy as np
    np.random.seed(42)

    num_cases = st.slider("Number of sample cases:", 100, 1000, 500, 50)

    # Generate synthetic scores based on domain
    if "Healthcare" in domain:
        scores = np.concatenate([
            np.random.beta(2, 8, int(num_cases * 0.3)),  # Low risk
            np.random.beta(5, 5, int(num_cases * 0.4)),  # Medium risk
            np.random.beta(8, 2, int(num_cases * 0.3))   # High risk
        ])
    elif "Banking" in domain:
        scores = np.concatenate([
            np.random.beta(2, 5, int(num_cases * 0.2)),  # Poor credit
            np.random.beta(5, 3, int(num_cases * 0.6)),  # Fair credit
            np.random.beta(8, 2, int(num_cases * 0.2))   # Good credit
        ])
    else:  # Retail
        scores = np.random.beta(5, 2, num_cases)

    scores = np.clip(scores, 0, 1)

    # Classify cases
    def classify_case(score):
        if allow_auto_reject and score < auto_reject_threshold:
            return 'Auto-Reject'
        elif score < human_review_lower:
            return 'Human Review (Low)'
        elif score < human_review_upper:
            return 'Human Review (Medium)'
        elif score < auto_approve_threshold:
            return 'Human Review (High)'
        else:
            return 'Auto-Approve'

    classifications = [classify_case(s) for s in scores]

    # Create histogram
    fig_hist = go.Figure()

    for zone_label, color in zip(labels, colors):
        zone_scores = [s for s, c in zip(scores, classifications) if c == zone_label]
        if zone_scores:
            fig_hist.add_trace(go.Histogram(
                x=zone_scores,
                name=zone_label,
                marker_color=color,
                opacity=0.7,
                nbinsx=30
            ))

    fig_hist.update_layout(
        barmode='stack',
        xaxis_title="Confidence Score",
        yaxis_title="Number of Cases",
        title=f"Distribution of {num_cases} Cases Across Decision Zones",
        height=400
    )

    st.plotly_chart(fig_hist, use_container_width=True)

    # Summary statistics
    st.subheader("Workload Analysis")

    from collections import Counter
    zone_counts = Counter(classifications)

    summary_data = []
    for label in labels:
        count = zone_counts.get(label, 0)
        pct = (count / num_cases) * 100 if num_cases > 0 else 0
        summary_data.append({
            'Zone': label,
            'Cases': count,
            'Percentage': f"{pct:.1f}%",
            'Requires Human': 'No' if 'Auto' in label else 'Yes'
        })

    st.table(pd.DataFrame(summary_data))

    st.markdown("---")

    st.subheader("Export Configuration")

    config = {
        'domain': domain,
        'thresholds': {
            'auto_approve': auto_approve_threshold,
            'human_review_lower': human_review_lower,
            'human_review_upper': human_review_upper,
            'auto_reject': auto_reject_threshold,
            'allow_auto_reject': allow_auto_reject
        },
        'generated_at': datetime.now().isoformat()
    }

    st.download_button(
        label="Download Configuration (JSON)",
        data=json.dumps(config, indent=2),
        file_name=f"a2a_decision_boundary_{domain.split()[0].lower()}.json",
        mime="application/json"
    )

def show_risk_assessment():
    st.title("✅ Risk Assessment Questionnaire")

    st.markdown("""
    This assessment helps determine if your AI system requires A2A framework implementation.
    Answer the questions below to receive a risk score and recommendations.
    """)

    if 'assessment_answers' not in st.session_state:
        st.session_state.assessment_answers = {}

    st.markdown("### Section 1: System Characteristics")

    col1, col2 = st.columns(2)

    with col1:
        q1 = st.radio(
            "1. Does your system make decisions that affect individuals' rights or access?",
            ["Yes", "No", "Uncertain"],
            key="q1"
        )

        q2 = st.radio(
            "2. Is the system deployed in a regulated industry (healthcare, finance, insurance)?",
            ["Yes", "No", "Uncertain"],
            key="q2"
        )

        q3 = st.radio(
            "3. Can decisions be easily reversed if errors occur?",
            ["Easily reversible", "Difficult to reverse", "Irreversible"],
            key="q3"
        )

        q4 = st.radio(
            "4. What is the frequency of decisions?",
            ["<10/day", "10-100/day", "100-1000/day", ">1000/day"],
            key="q4"
        )

    with col2:
        q5 = st.radio(
            "5. Does the system learn or adapt after deployment?",
            ["Yes, continuously", "Yes, with human approval", "No, static model"],
            key="q5"
        )

        q6 = st.radio(
            "6. Are there existing regulatory requirements for explainability?",
            ["Yes, strict", "Yes, moderate", "No"],
            key="q6"
        )

        q7 = st.radio(
            "7. What is the potential impact of incorrect decisions?",
            ["Low (inconvenience)", "Medium (financial loss)", "High (health/safety)", "Critical (life-threatening)"],
            key="q7"
        )

        q8 = st.radio(
            "8. Do you currently have human oversight mechanisms?",
            ["Yes, comprehensive", "Yes, limited", "No"],
            key="q8"
        )

    st.markdown("### Section 2: Operational Context")

    col3, col4 = st.columns(2)

    with col3:
        q9 = st.radio(
            "9. How quickly must decisions typically be made?",
            ["Real-time (<1 sec)", "Near real-time (1-60 sec)", "Standard (1-60 min)", "Extended (>1 hour)"],
            key="q9"
        )

        q10 = st.radio(
            "10. Are domain experts available for escalations?",
            ["24/7 availability", "Business hours only", "Limited availability"],
            key="q10"
        )

    with col4:
        q11 = st.radio(
            "11. Have you experienced bias or fairness issues?",
            ["Yes, significant", "Yes, minor", "No", "Unknown"],
            key="q11"
        )

        q12 = st.radio(
            "12. Is there external audit or regulatory oversight?",
            ["Yes, regular", "Yes, occasional", "No"],
            key="q12"
        )

    st.markdown("---")

    if st.button("Calculate Risk Score", type="primary"):
        # Calculate risk score
        risk_score = 0
        recommendations = []

        # Scoring logic
        if q1 == "Yes":
            risk_score += 15
            recommendations.append("High-impact decisions require explicit authority boundaries")

        if q2 == "Yes":
            risk_score += 10
            recommendations.append("Regulated industry: implement comprehensive governance")

        if q3 == "Irreversible":
            risk_score += 20
            recommendations.append("Irreversible decisions require multi-layer approval")
        elif q3 == "Difficult to reverse":
            risk_score += 10

        if q4 == ">1000/day":
            risk_score += 5
            recommendations.append("High volume: automate monitoring with clear escalation")
        elif q4 == "100-1000/day":
            risk_score += 3

        if q5 == "Yes, continuously":
            risk_score += 15
            recommendations.append("Continuous learning requires behavioral regulation monitoring")
        elif q5 == "Yes, with human approval":
            risk_score += 5

        if q6 == "Yes, strict":
            risk_score += 10
            recommendations.append("Implement contextual explainability for regulatory compliance")

        if q7 == "Critical (life-threatening)":
            risk_score += 25
            recommendations.append("Critical impact: mandatory A2A implementation")
        elif q7 == "High (health/safety)":
            risk_score += 15
            recommendations.append("High impact: strong governance framework required")
        elif q7 == "Medium (financial loss)":
            risk_score += 8

        if q8 == "No":
            risk_score += 10
            recommendations.append("No oversight: implement human-in-the-loop immediately")
        elif q8 == "Yes, limited":
            risk_score += 5

        if q9 == "Real-time (<1 sec)":
            risk_score += 5
            recommendations.append("Real-time systems: implement temporal layering")

        if q10 == "Limited availability":
            risk_score += 8
            recommendations.append("Limited expert access: develop clear escalation protocols")

        if q11 == "Yes, significant":
            risk_score += 12
            recommendations.append("Bias issues detected: audit decision boundaries and explanations")
        elif q11 == "Yes, minor":
            risk_score += 5

        if q12 == "Yes, regular":
            risk_score += 5
            recommendations.append("Regular audits: ensure documentation of governance processes")

        # Display results
        st.markdown("### Assessment Results")

        # Risk level determination
        if risk_score >= 70:
            risk_level = "CRITICAL"
            risk_color = "#ff6b6b"
            risk_message = "Immediate A2A implementation strongly recommended"
        elif risk_score >= 50:
            risk_level = "HIGH"
            risk_color = "#feca57"
            risk_message = "A2A implementation recommended within 3 months"
        elif risk_score >= 30:
            risk_level = "MEDIUM"
            risk_color = "#48dbfb"
            risk_message = "Consider A2A framework for governance enhancement"
        else:
            risk_level = "LOW"
            risk_color = "#1dd1a1"
            risk_message = "Basic governance may be sufficient, monitor for changes"

        col_r1, col_r2, col_r3 = st.columns(3)

        with col_r1:
            st.markdown(f"""
            <div style="background-color: {risk_color}; padding: 2rem; border-radius: 10px; text-align: center;">
                <h2 style="color: white; margin: 0;">Risk Level</h2>
                <h1 style="color: white; margin: 0.5rem 0;">{risk_level}</h1>
            </div>
            """, unsafe_allow_html=True)

        with col_r2:
            st.metric("Risk Score", f"{risk_score}/100")

        with col_r3:
            st.metric("Priority", "1" if risk_score >= 70 else "2" if risk_score >= 50 else "3")

        st.info(risk_message)

        st.markdown("### Specific Recommendations")

        if recommendations:
            for i, rec in enumerate(recommendations, 1):
                st.markdown(f"{i}. {rec}")
        else:
            st.markdown("No specific recommendations at this risk level.")

        st.markdown("### Suggested HAUL Framework Components")

        components = []

        if risk_score >= 50:
            components.extend([
                "✓ Implement all four core principles",
                "✓ Deploy three-layer temporal architecture",
                "✓ Establish formal escalation protocols",
                "✓ Deploy comprehensive monitoring dashboard"
            ])
        elif risk_score >= 30:
            components.extend([
                "✓ Implement Principle 1 (Speed-Authority Separation)",
                "✓ Deploy two-layer architecture (Real-time + Diagnostic)",
                "✓ Establish basic escalation protocols"
            ])
        else:
            components.extend([
                "○ Consider Speed-Authority Separation for high-risk cases",
                "○ Document decision procedures"
            ])

        for comp in components:
            st.markdown(comp)

        st.markdown("---")

        # Export results
        results = {
            'risk_score': risk_score,
            'risk_level': risk_level,
            'recommendations': recommendations,
            'assessment_date': datetime.now().isoformat(),
            'questions': {
                'q1': q1, 'q2': q2, 'q3': q3, 'q4': q4,
                'q5': q5, 'q6': q6, 'q7': q7, 'q8': q8,
                'q9': q9, 'q10': q10, 'q11': q11, 'q12': q12
            }
        }

        st.download_button(
            label="Download Assessment Report (JSON)",
            data=json.dumps(results, indent=2),
            file_name=f"a2a_risk_assessment_{datetime.now().strftime('%Y%m%d')}.json",
            mime="application/json"
        )

def show_use_case():
    st.title("📝 Use Case Generator")

    st.markdown("""
    Generate customized A2A implementation templates for your specific domain and use case.
    """)

    # Use case selection
    col1, col2 = st.columns([1, 1])

    with col1:
        domain = st.selectbox(
            "Select Domain:",
            [
                "Healthcare",
                "Banking & Finance",
                "Retail & E-commerce",
                "Insurance",
                "Human Resources",
                "Legal",
                "Manufacturing",
                "Transportation",
                "Custom"
            ]
        )

        if domain == "Healthcare":
            use_cases = [
                "ICU Sepsis Detection",
                "Diagnostic Imaging Analysis",
                "Medication Dosing Recommendations",
                "Patient Readmission Risk",
                "Surgical Risk Assessment"
            ]
        elif domain == "Banking & Finance":
            use_cases = [
                "Credit Underwriting",
                "Fraud Detection",
                "Loan Approval",
                "Investment Recommendations",
                "Anti-Money Laundering"
            ]
        elif domain == "Retail & E-commerce":
            use_cases = [
                "Dynamic Pricing",
                "Inventory Management",
                "Product Recommendations",
                "Demand Forecasting",
                "Customer Churn Prediction"
            ]
        else:
            use_cases = ["Custom Use Case"]

        use_case = st.selectbox("Select Use Case:", use_cases)

    with col2:
        st.markdown("### Configuration")

        decision_frequency = st.selectbox(
            "Decision Frequency:",
            ["Real-time (<1 sec)", "High (100s/day)", "Medium (10s/day)", "Low (<10/day)"]
        )

        reversibility = st.selectbox(
            "Decision Reversibility:",
            ["Easily reversible", "Difficult to reverse", "Irreversible"]
        )

        regulatory_context = st.multiselect(
            "Regulatory Requirements:",
            ["HIPAA", "GDPR", "Fair Lending (ECOA/FCRA)", "FDA", "SOX", "PCI DSS", "State pricing laws"]
        )

    st.markdown("---")

    if st.button("Generate Use Case Template", type="primary"):
        st.markdown("## Generated Use Case Template")

        st.markdown(f"### {use_case} - A2A Implementation")

        st.markdown(f"""
        **Domain:** {domain}
        **Decision Frequency:** {decision_frequency}
        **Reversibility:** {reversibility}
        **Regulatory Context:** {', '.join(regulatory_context) if regulatory_context else 'Not specified'}
        """)

        st.markdown("---")

        # Principle 1: Separation of Speed and Authority
        st.markdown("### Principle 1: Separation of Speed and Authority")

        if domain == "Healthcare" and use_case == "ICU Sepsis Detection":
            st.markdown("""
            **AI Responsibilities (Speed):**
            - Continuous monitoring of vital signs (24/7)
            - Pattern detection for sepsis indicators
            - Risk score calculation every 30 seconds
            - Automatic alert generation when risk > 0.8

            **Human Responsibilities (Authority):**
            - Review AI-flagged cases
            - Clinical assessment and diagnosis
            - Treatment decisions (antibiotics, fluids)
            - Override AI recommendations when clinically indicated

            **Implementation:**
            ```python
            class SepsisMonitoringSystem:
                def monitor_patient(self, patient_id):
                    # AI: Speed (continuous monitoring)
                    vitals = self.get_realtime_vitals(patient_id)
                    risk_score = self.calculate_sepsis_risk(vitals)

                    if risk_score > 0.8:
                        alert = self.generate_alert(patient_id, risk_score, vitals)
                        self.notify_clinician(alert)
                        # NO TREATMENT EXECUTION - clinician decides

                    return {'monitoring': 'active', 'authority': 'clinician'}
            ```
            """)

        elif domain == "Banking & Finance" and use_case == "Credit Underwriting":
            st.markdown("""
            **AI Responsibilities (Speed):**
            - Automated credit score calculation
            - Risk assessment based on credit history, income, debt
            - Identification of anomalous applications
            - Generation of preliminary recommendations

            **Human Responsibilities (Authority):**
            - Final approval/denial decisions
            - Review of borderline cases (scores 600-680)
            - Compliance verification (fair lending)
            - Exception handling and appeals

            **Implementation:**
            ```python
            class CreditUnderwritingSystem:
                def process_application(self, application):
                    # AI: Speed (fast assessment)
                    credit_score = self.calculate_credit_score(application)
                    risk_assessment = self.assess_risk(application)

                    # Human: Authority (final decision)
                    if credit_score >= 680:
                        recommendation = 'APPROVE'
                        requires_human = False
                    elif credit_score <= 600:
                        recommendation = 'DENY'
                        requires_human = True  # Fair lending review
                    else:
                        recommendation = 'REVIEW'
                        requires_human = True

                    return {
                        'score': credit_score,
                        'recommendation': recommendation,
                        'requires_human_review': requires_human,
                        'authority': 'loan_officer'
                    }
            ```
            """)

        else:  # Generic template
            st.markdown(f"""
            **AI Responsibilities (Speed):**
            - Continuous monitoring and data collection
            - Pattern detection and anomaly identification
            - Risk score calculation
            - Alert generation for human review

            **Human Responsibilities (Authority):**
            - Final decision-making
            - Review of AI recommendations
            - Exception handling
            - Override authority when needed

            **Implementation Pattern:**
            - AI handles high-frequency, low-latency tasks
            - Humans retain all execution authority
            - Clear escalation protocols defined
            """)

        st.markdown("---")

        # Principle 2: Temporal Layering
        st.markdown("### Principle 2: Temporal Layering of Agency")

        st.markdown("""
        **Layer 1: Real-Time Monitoring** (milliseconds to seconds)
        - Continuous data stream processing
        - Threshold monitoring
        - Alert generation
        - NO execution authority

        **Layer 2: Diagnostic Assessment** (seconds to minutes)
        - Risk quantification with confidence intervals
        - Evidence synthesis
        - Recommendation generation
        - Context provision for human decision-makers

        **Layer 3: Planning & Optimization** (minutes to hours)
        - Scenario exploration (what-if analysis)
        - Long-term trend analysis
        - Policy simulation
        - Strategic decision support
        """)

        # Create temporal layer diagram
        fig_temporal = go.Figure()

        layers_data = {
            'Layer': ['Real-Time', 'Diagnostic', 'Planning'],
            'Timeframe': ['<1 sec', '1-60 sec', '60+ sec'],
            'Authority': ['Alert Only', 'Recommend', 'Optimize'],
            'Human Involvement': ['Passive', 'Active', 'Strategic']
        }

        fig_temporal.add_trace(go.Table(
            header=dict(values=list(layers_data.keys()),
                       fill_color='#1f77b4',
                       font=dict(color='white', size=12),
                       align='left'),
            cells=dict(values=list(layers_data.values()),
                      fill_color='#f0f2f6',
                      align='left')
        ))

        fig_temporal.update_layout(height=200, margin=dict(l=0, r=0, t=0, b=0))
        st.plotly_chart(fig_temporal, use_container_width=True)

        st.markdown("---")

        # Principle 3: Contextual Explainability
        st.markdown("### Principle 3: Contextual Explainability")

        if domain == "Healthcare":
            st.markdown("""
            **Target Audience:** Clinicians (doctors, nurses)

            **Explanation Strategy:**
            - Use clinical terminology and reasoning patterns
            - Reference evidence-based guidelines
            - Provide physiological explanations
            - Include confidence intervals (conformal prediction)

            **Example Explanation:**
            ```
            SEPSIS RISK ALERT - HIGH CONFIDENCE

            Primary Clinical Indicators:
            • Elevated lactate (4.2 mmol/L) → tissue hypoxia
            • Rising WBC count (18,000) → active infection
            • Decreasing BP trend (MAP <65) → early shock
            • Increasing heart rate (110 bpm) → compensatory response

            Clinical Reasoning:
            Pattern consistent with SIRS criteria (3/4 met)
            Progression suggests early septic shock

            Recommended Action:
            Consider immediate sepsis bundle:
            - Blood cultures before antibiotics
            - Broad-spectrum antibiotics within 1 hour
            - Fluid resuscitation (30 mL/kg crystalloid)
            - Lactate monitoring

            Confidence: 87% (82-94% conformal interval)
            Similar Cases: 156 in training set, 89% confirmed sepsis
            ```
            """)

        elif domain == "Banking & Finance":
            st.markdown("""
            **Target Audience:** Loan Officers

            **Explanation Strategy:**
            - Focus on credit factors and lending criteria
            - Reference fair lending compliance
            - Provide comparative context
            - Highlight key risk drivers

            **Example Explanation:**
            ```
            CREDIT ASSESSMENT - MODERATE RISK

            Credit Score: 652 (Fair)

            Key Factors:
            ✓ Stable employment (5 years, verified)
            ✓ Low debt-to-income ratio (28%)
            ⚠ Limited credit history (2 years)
            ⚠ Recent credit inquiry (30 days ago)
            ✗ One 30-day late payment (12 months ago)

            Risk Assessment:
            - Default probability: 8.2% (industry avg: 6.1% for this segment)
            - Recommended interest rate: Prime + 3.5%
            - Suggested loan terms: 36 months, $15K max

            Compliance Notes:
            - No protected class factors used in decision
            - Alternative credit data available (rent payments: excellent)
            - Fair lending review recommended for borderline case

            Recommendation: HUMAN REVIEW REQUIRED
            ```
            """)

        else:  # Generic
            st.markdown("""
            **Explanation Principles:**
            - Match domain expert mental models
            - Use familiar terminology and concepts
            - Provide actionable insights, not just transparency
            - Include uncertainty quantification
            - Reference relevant benchmarks or comparisons
            """)

        st.markdown("---")

        # Principle 4: Behavioral Regulation
        st.markdown("### Principle 4: Behavioral Regulation")

        st.markdown("""
        **Leading Indicators to Monitor:**

        1. **Model Confidence Trends**
           - Average confidence scores over time
           - Confidence degradation patterns
           - Increasing uncertainty in predictions

        2. **Data Drift Detection**
           - Input distribution shifts
           - Feature importance changes
           - Population characteristic drift

        3. **Near-Miss Events**
           - Cases requiring human override
           - Close-call scenarios
           - Borderline decisions

        4. **Human Override Patterns**
           - Frequency of AI recommendation rejections
           - Systematic override patterns
           - Reasons for overrides

        5. **Escalation Metrics**
           - Time to human review
           - Review completion rates
           - Escalation volume trends

        **Monitoring Dashboard Metrics:**
        """)

        # Create sample monitoring dashboard
        monitoring_metrics = {
            'Metric': [
                'Avg. Confidence Score',
                'Data Drift Score',
                'Override Rate',
                'Near-Miss Events',
                'Escalation Time'
            ],
            'Current': ['0.82', '0.15', '12%', '23', '4.2 min'],
            'Threshold': ['0.75', '0.25', '20%', '50', '10 min'],
            'Status': ['✓ Normal', '✓ Normal', '✓ Normal', '✓ Normal', '✓ Normal']
        }

        st.table(pd.DataFrame(monitoring_metrics))

        st.markdown("""
        **Alert Triggers:**
        - Confidence score drops below 0.75 for >10% of cases
        - Data drift score exceeds 0.25
        - Override rate exceeds 20%
        - Near-miss events exceed 50/week
        - Average escalation time exceeds 10 minutes
        """)

        st.markdown("---")

        # Implementation Roadmap
        st.markdown("### Suggested Implementation Roadmap")

        roadmap = f"""
        **Phase 1: Assessment (Weeks 1-2)**
        - [ ] Complete risk assessment questionnaire
        - [ ] Document current decision processes
        - [ ] Identify regulatory requirements
        - [ ] Define success metrics

        **Phase 2: Design (Weeks 3-6)**
        - [ ] Design temporal layer architecture
        - [ ] Define decision boundaries
        - [ ] Create escalation protocols
        - [ ] Develop explanation templates

        **Phase 3: Development (Weeks 7-10)**
        - [ ] Implement real-time monitoring layer
        - [ ] Build diagnostic assessment tools
        - [ ] Create planning/optimization module
        - [ ] Integrate explanation generation

        **Phase 4: Deployment (Weeks 11-12)**
        - [ ] Pilot with limited user group
        - [ ] Train domain experts on system
        - [ ] Establish monitoring dashboard
        - [ ] Document governance processes

        **Phase 5: Operations (Ongoing)**
        - [ ] Monitor leading indicators
        - [ ] Conduct quarterly governance reviews
        - [ ] Update models with human approval
        - [ ] Maintain regulatory compliance
        """

        st.markdown(roadmap)

        # Export template
        st.markdown("---")

        st.markdown("### Export Use Case Template")

        template_content = f"""# HAUL Framework Implementation Template

## Use Case: {use_case}

**Domain:** {domain}
**Decision Frequency:** {decision_frequency}
**Reversibility:** {reversibility}
**Regulatory Context:** {', '.join(regulatory_context) if regulatory_context else 'Not specified'}
**Generated:** {datetime.now().strftime('%Y-%m-%d')}

---

## Principle 1: Separation of Speed and Authority

[Implementation details as generated above]

## Principle 2: Temporal Layering of Agency

[Three-layer architecture details]

## Principle 3: Contextual Explainability

[Domain-specific explanation strategy]

## Principle 4: Behavioral Regulation

[Leading indicators and monitoring plan]

## Implementation Roadmap

[12-week deployment plan]

---

*Generated by HAUL Framework Toolkit*
*For questions: hj@himanshujoshi.ai*
"""

        st.download_button(
            label="Download Use Case Template (Markdown)",
            data=template_content,
            file_name=f"a2a_usecase_{use_case.lower().replace(' ', '_')}.md",
            mime="text/markdown"
        )

def show_metrics():
    st.title("📈 Metrics Dashboard Template")

    st.markdown("""
    Configure and visualize governance metrics for your A2A implementation.
    This template can be adapted to your specific monitoring needs.
    """)

    # Time range selector
    col1, col2, col3 = st.columns(3)

    with col1:
        time_range = st.selectbox(
            "Time Range:",
            ["Last 24 Hours", "Last 7 Days", "Last 30 Days", "Last 90 Days"]
        )

    with col2:
        metric_refresh = st.selectbox(
            "Refresh Rate:",
            ["Real-time", "Every 5 min", "Every 30 min", "Hourly"]
        )

    with col3:
        alert_threshold = st.selectbox(
            "Alert Sensitivity:",
            ["Low", "Medium", "High"]
        )

    st.markdown("---")

    # Generate synthetic data
    import numpy as np
    from datetime import datetime, timedelta

    if time_range == "Last 24 Hours":
        periods = 24
        freq = 'H'
    elif time_range == "Last 7 Days":
        periods = 7
        freq = 'D'
    elif time_range == "Last 30 Days":
        periods = 30
        freq = 'D'
    else:
        periods = 90
        freq = 'D'

    dates = pd.date_range(end=datetime.now(), periods=periods, freq=freq)

    np.random.seed(42)

    # Key metrics
    col_m1, col_m2, col_m3, col_m4 = st.columns(4)

    with col_m1:
        st.metric(
            "Avg Confidence",
            "0.84",
            "+0.02",
            help="Average model confidence score"
        )

    with col_m2:
        st.metric(
            "Human Review Rate",
            "18%",
            "-2%",
            help="Percentage of cases requiring human review"
        )

    with col_m3:
        st.metric(
            "Override Rate",
            "8%",
            "+1%",
            delta_color="inverse",
            help="Rate at which humans override AI recommendations"
        )

    with col_m4:
        st.metric(
            "Avg Response Time",
            "3.2 min",
            "-0.5 min",
            help="Average time to human decision"
        )

    st.markdown("---")

    # Tab organization
    metric_tab1, metric_tab2, metric_tab3, metric_tab4 = st.tabs([
        "Model Performance",
        "Human Oversight",
        "Behavioral Monitoring",
        "Compliance"
    ])

    with metric_tab1:
        st.subheader("Model Performance Metrics")

        # Confidence score trend
        confidence_scores = 0.85 + np.random.normal(0, 0.03, periods)
        confidence_scores = np.clip(confidence_scores, 0.7, 0.95)

        fig_conf = go.Figure()
        fig_conf.add_trace(go.Scatter(
            x=dates,
            y=confidence_scores,
            mode='lines+markers',
            name='Confidence Score',
            line=dict(color='#1f77b4', width=2)
        ))

        fig_conf.add_hline(y=0.75, line_dash="dash", line_color="red",
                          annotation_text="Threshold (0.75)")

        fig_conf.update_layout(
            title="Average Confidence Score Trend",
            xaxis_title="Date",
            yaxis_title="Confidence Score",
            height=400
        )

        st.plotly_chart(fig_conf, use_container_width=True)

        # Accuracy and precision
        col_p1, col_p2 = st.columns(2)

        with col_p1:
            accuracy_data = 0.91 + np.random.normal(0, 0.02, periods)
            precision_data = 0.88 + np.random.normal(0, 0.025, periods)

            fig_acc = go.Figure()
            fig_acc.add_trace(go.Scatter(x=dates, y=accuracy_data, name='Accuracy', line=dict(color='#2ecc71')))
            fig_acc.add_trace(go.Scatter(x=dates, y=precision_data, name='Precision', line=dict(color='#3498db')))
            fig_acc.update_layout(title="Accuracy & Precision", height=300)
            st.plotly_chart(fig_acc, use_container_width=True)

        with col_p2:
            recall_data = 0.89 + np.random.normal(0, 0.02, periods)
            f1_data = 0.88 + np.random.normal(0, 0.02, periods)

            fig_f1 = go.Figure()
            fig_f1.add_trace(go.Scatter(x=dates, y=recall_data, name='Recall', line=dict(color='#e74c3c')))
            fig_f1.add_trace(go.Scatter(x=dates, y=f1_data, name='F1 Score', line=dict(color='#9b59b6')))
            fig_f1.update_layout(title="Recall & F1 Score", height=300)
            st.plotly_chart(fig_f1, use_container_width=True)

    with metric_tab2:
        st.subheader("Human Oversight Metrics")

        # Human review volume
        review_counts = np.random.poisson(45, periods)
        auto_counts = np.random.poisson(200, periods)

        fig_review = go.Figure()
        fig_review.add_trace(go.Bar(x=dates, y=auto_counts, name='Automated', marker_color='#1dd1a1'))
        fig_review.add_trace(go.Bar(x=dates, y=review_counts, name='Human Review', marker_color='#feca57'))

        fig_review.update_layout(
            title="Decision Volume: Automated vs Human Review",
            xaxis_title="Date",
            yaxis_title="Number of Decisions",
            barmode='stack',
            height=400
        )

        st.plotly_chart(fig_review, use_container_width=True)

        # Review time distribution
        col_r1, col_r2 = st.columns(2)

        with col_r1:
            review_times = np.random.exponential(3.5, 1000)
            review_times = review_times[review_times < 15]  # Cap at 15 min

            fig_time = go.Figure()
            fig_time.add_trace(go.Histogram(
                x=review_times,
                nbinsx=30,
                marker_color='#48dbfb',
                name='Review Time'
            ))
            fig_time.update_layout(
                title="Review Time Distribution",
                xaxis_title="Time (minutes)",
                yaxis_title="Frequency",
                height=300
            )
            st.plotly_chart(fig_time, use_container_width=True)

        with col_r2:
            override_rate = 0.08 + np.random.normal(0, 0.02, periods)
            override_rate = np.clip(override_rate, 0, 0.3)

            fig_override = go.Figure()
            fig_override.add_trace(go.Scatter(
                x=dates,
                y=override_rate * 100,
                mode='lines+markers',
                line=dict(color='#ff6b6b', width=2),
                name='Override Rate'
            ))
            fig_override.add_hline(y=20, line_dash="dash", line_color="red",
                                  annotation_text="Alert Threshold (20%)")
            fig_override.update_layout(
                title="AI Recommendation Override Rate",
                xaxis_title="Date",
                yaxis_title="Override Rate (%)",
                height=300
            )
            st.plotly_chart(fig_override, use_container_width=True)

    with metric_tab3:
        st.subheader("Behavioral Monitoring (Leading Indicators)")

        # Data drift
        drift_scores = 0.12 + np.random.normal(0, 0.05, periods)
        drift_scores = np.clip(drift_scores, 0, 0.4)

        fig_drift = go.Figure()
        fig_drift.add_trace(go.Scatter(
            x=dates,
            y=drift_scores,
            mode='lines+markers',
            fill='tozeroy',
            line=dict(color='#5f27cd', width=2),
            name='Drift Score'
        ))
        fig_drift.add_hline(y=0.25, line_dash="dash", line_color="red",
                           annotation_text="Alert Threshold (0.25)")
        fig_drift.update_layout(
            title="Data Drift Detection",
            xaxis_title="Date",
            yaxis_title="Drift Score",
            height=400
        )

        st.plotly_chart(fig_drift, use_container_width=True)

        # Near-miss events
        col_b1, col_b2 = st.columns(2)

        with col_b1:
            near_misses = np.random.poisson(8, periods)

            fig_near = go.Figure()
            fig_near.add_trace(go.Bar(
                x=dates,
                y=near_misses,
                marker_color='#feca57',
                name='Near-Miss Events'
            ))
            fig_near.add_hline(y=15, line_dash="dash", line_color="red",
                              annotation_text="Investigation Threshold")
            fig_near.update_layout(
                title="Near-Miss Events",
                xaxis_title="Date",
                yaxis_title="Count",
                height=300
            )
            st.plotly_chart(fig_near, use_container_width=True)

        with col_b2:
            # Confidence distribution shift
            early_conf = np.random.beta(8, 2, 500)
            recent_conf = np.random.beta(7, 2.5, 500)

            fig_shift = go.Figure()
            fig_shift.add_trace(go.Histogram(
                x=early_conf,
                name=f'{periods} days ago',
                opacity=0.6,
                marker_color='#1dd1a1',
                nbinsx=30
            ))
            fig_shift.add_trace(go.Histogram(
                x=recent_conf,
                name='Current',
                opacity=0.6,
                marker_color='#ff6b6b',
                nbinsx=30
            ))
            fig_shift.update_layout(
                title="Confidence Distribution Shift",
                xaxis_title="Confidence Score",
                yaxis_title="Frequency",
                barmode='overlay',
                height=300
            )
            st.plotly_chart(fig_shift, use_container_width=True)

    with metric_tab4:
        st.subheader("Compliance & Audit Metrics")

        # Decision audit trail
        st.markdown("### Recent High-Risk Decisions")

        audit_data = {
            'Timestamp': [
                datetime.now() - timedelta(hours=i*2)
                for i in range(10)
            ],
            'Case ID': [f'CASE-{1000+i}' for i in range(10)],
            'AI Score': np.random.uniform(0.4, 0.9, 10).round(2),
            'AI Recommendation': np.random.choice(['Approve', 'Review', 'Deny'], 10),
            'Human Decision': np.random.choice(['Approved', 'Denied', 'Pending'], 10),
            'Review Time (min)': np.random.uniform(1, 8, 10).round(1)
        }

        audit_df = pd.DataFrame(audit_data)
        audit_df['Timestamp'] = audit_df['Timestamp'].dt.strftime('%Y-%m-%d %H:%M')

        st.dataframe(audit_df, use_container_width=True, hide_index=True)

        # Compliance metrics
        st.markdown("### Compliance Checklist")

        compliance_items = [
            {'Requirement': 'Human oversight on high-risk decisions', 'Status': '✓ Compliant', 'Coverage': '100%'},
            {'Requirement': 'Decision explainability documentation', 'Status': '✓ Compliant', 'Coverage': '98%'},
            {'Requirement': 'Audit trail retention (90 days)', 'Status': '✓ Compliant', 'Coverage': '100%'},
            {'Requirement': 'Bias monitoring and reporting', 'Status': '✓ Compliant', 'Coverage': '95%'},
            {'Requirement': 'Model update governance', 'Status': '○ Partial', 'Coverage': '85%'},
            {'Requirement': 'Incident response protocols', 'Status': '✓ Compliant', 'Coverage': '100%'}
        ]

        st.table(pd.DataFrame(compliance_items))

    st.markdown("---")

    st.markdown("### Export Dashboard Configuration")

    dashboard_config = {
        'time_range': time_range,
        'refresh_rate': metric_refresh,
        'alert_sensitivity': alert_threshold,
        'metrics': {
            'model_performance': ['confidence', 'accuracy', 'precision', 'recall', 'f1'],
            'human_oversight': ['review_volume', 'review_time', 'override_rate'],
            'behavioral': ['data_drift', 'near_miss', 'confidence_shift'],
            'compliance': ['audit_trail', 'explainability', 'bias_monitoring']
        },
        'thresholds': {
            'confidence_min': 0.75,
            'override_rate_max': 0.20,
            'drift_score_max': 0.25,
            'near_miss_max': 15
        },
        'generated_at': datetime.now().isoformat()
    }

    st.download_button(
        label="Download Dashboard Config (JSON)",
        data=json.dumps(dashboard_config, indent=2),
        file_name="a2a_dashboard_config.json",
        mime="application/json"
    )

def show_roadmap():
    st.title("🗺️ Implementation Roadmap Builder")

    st.markdown("""
    Create a customized implementation roadmap for deploying the A2A framework in your organization.
    """)

    # Configuration
    col1, col2 = st.columns(2)

    with col1:
        org_size = st.selectbox(
            "Organization Size:",
            ["Small (<100 employees)", "Medium (100-1000)", "Large (>1000)"]
        )

        ai_maturity = st.selectbox(
            "AI Maturity Level:",
            ["Getting Started", "Some AI Systems", "Mature AI Practice"]
        )

    with col2:
        urgency = st.selectbox(
            "Implementation Urgency:",
            ["Standard (12 weeks)", "Accelerated (8 weeks)", "Extended (16 weeks)"]
        )

        team_size = st.number_input(
            "Dedicated Team Size:",
            min_value=1,
            max_value=20,
            value=4,
            help="Number of people dedicated to implementation"
        )

    st.markdown("---")

    if st.button("Generate Roadmap", type="primary"):
        st.markdown("## Implementation Roadmap")

        # Adjust timeline based on urgency
        if urgency == "Accelerated (8 weeks)":
            phase_durations = [1, 2, 3, 2]
        elif urgency == "Extended (16 weeks)":
            phase_durations = [3, 4, 5, 4]
        else:  # Standard
            phase_durations = [2, 3, 4, 3]

        total_weeks = sum(phase_durations)

        st.info(f"Total Duration: {total_weeks} weeks | Team Size: {team_size} people")

        # Phase 1: Assessment
        st.markdown(f"### Phase 1: Assessment & Planning ({phase_durations[0]} weeks)")

        st.markdown("""
        **Objectives:**
        - Understand current AI system landscape
        - Identify regulatory requirements
        - Assess organizational readiness
        - Define success criteria

        **Key Activities:**
        """)

        phase1_tasks = [
            "Complete organizational AI inventory",
            "Conduct risk assessment for each AI system",
            "Map regulatory requirements (HIPAA, GDPR, etc.)",
            "Interview stakeholders (data scientists, domain experts, legal)",
            "Document current decision processes and pain points",
            "Identify high-priority use cases for A2A implementation",
            "Define success metrics and KPIs",
            "Secure executive sponsorship and budget"
        ]

        for task in phase1_tasks:
            st.markdown(f"- [ ] {task}")

        st.markdown("""
        **Deliverables:**
        - AI system inventory report
        - Risk assessment results
        - Regulatory compliance checklist
        - Prioritized use case list
        - Project charter and success criteria
        """)

        st.markdown("---")

        # Phase 2: Design
        week_start = phase_durations[0] + 1
        week_end = week_start + phase_durations[1] - 1
        st.markdown(f"### Phase 2: Architecture & Design (Weeks {week_start}-{week_end})")

        st.markdown("""
        **Objectives:**
        - Design A2A implementation for priority use cases
        - Define decision boundaries and escalation protocols
        - Create explanation templates
        - Plan monitoring and governance infrastructure

        **Key Activities:**
        """)

        phase2_tasks = [
            "Design three-layer temporal architecture (Real-time, Diagnostic, Planning)",
            "Define decision boundaries (auto-approve, human review, auto-reject)",
            "Create escalation protocols and SLAs",
            "Design domain-specific explanation templates",
            "Plan behavioral monitoring dashboard",
            "Define data drift and near-miss detection strategies",
            "Create governance documentation templates",
            "Design audit trail and compliance reporting"
        ]

        for task in phase2_tasks:
            st.markdown(f"- [ ] {task}")

        st.markdown("""
        **Deliverables:**
        - System architecture diagrams
        - Decision boundary specifications
        - Escalation protocol documentation
        - Explanation template library
        - Monitoring dashboard mockups
        - Governance process documentation
        """)

        st.markdown("---")

        # Phase 3: Development & Integration
        week_start = sum(phase_durations[:2]) + 1
        week_end = week_start + phase_durations[2] - 1
        st.markdown(f"### Phase 3: Development & Integration (Weeks {week_start}-{week_end})")

        st.markdown("""
        **Objectives:**
        - Implement A2A components
        - Integrate with existing AI systems
        - Build monitoring infrastructure
        - Prepare training materials

        **Key Activities:**
        """)

        phase3_tasks = [
            "Implement real-time monitoring layer (alerts, thresholds)",
            "Build diagnostic assessment module (risk scoring, confidence intervals)",
            "Create planning/optimization layer (scenario generation)",
            "Integrate explanation generation into decision workflows",
            "Develop monitoring dashboard (leading indicators)",
            "Implement data drift detection",
            "Build audit trail and compliance reporting",
            "Create user training materials and documentation",
            "Conduct internal testing and validation",
            "Set up staging environment for pilot"
        ]

        for task in phase3_tasks:
            st.markdown(f"- [ ] {task}")

        st.markdown("""
        **Deliverables:**
        - Implemented A2A system components
        - Integrated monitoring dashboard
        - User training materials
        - Technical documentation
        - Test results and validation report
        - Pilot deployment plan
        """)

        st.markdown("---")

        # Phase 4: Deployment & Operationalization
        week_start = sum(phase_durations[:3]) + 1
        week_end = week_start + phase_durations[3] - 1
        st.markdown(f"### Phase 4: Deployment & Operationalization (Weeks {week_start}-{week_end})")

        st.markdown("""
        **Objectives:**
        - Deploy to production with pilot user group
        - Train domain experts and operators
        - Establish operational procedures
        - Monitor and optimize

        **Key Activities:**
        """)

        phase4_tasks = [
            "Deploy to production environment (pilot group)",
            "Conduct user training sessions (domain experts)",
            "Establish on-call and escalation procedures",
            "Monitor leading indicators (confidence, drift, near-miss)",
            "Collect user feedback and identify issues",
            "Optimize decision boundaries based on real data",
            "Refine explanation templates based on user feedback",
            "Conduct formal governance review",
            "Document lessons learned",
            "Plan full-scale rollout"
        ]

        for task in phase4_tasks:
            st.markdown(f"- [ ] {task}")

        st.markdown("""
        **Deliverables:**
        - Production deployment
        - Trained user base
        - Operational playbooks
        - Initial performance metrics
        - Governance review report
        - Full rollout plan
        """)

        st.markdown("---")

        # Ongoing Operations
        st.markdown("### Phase 5: Ongoing Operations")

        st.markdown("""
        **Continuous Activities:**
        - Daily: Monitor dashboard for alert conditions
        - Weekly: Review near-miss events and override patterns
        - Monthly: Analyze leading indicators and drift metrics
        - Quarterly: Governance review and model update assessment
        - Annually: Comprehensive audit and regulatory compliance review

        **Key Metrics to Track:**
        """)

        ongoing_metrics = {
            'Metric': [
                'Average Confidence Score',
                'Data Drift Score',
                'Override Rate',
                'Human Review Rate',
                'Average Response Time',
                'Near-Miss Events',
                'Compliance Status'
            ],
            'Target': ['≥0.80', '≤0.20', '≤15%', '≤25%', '≤5 min', '≤10/week', '100%'],
            'Frequency': ['Daily', 'Weekly', 'Weekly', 'Daily', 'Daily', 'Weekly', 'Quarterly']
        }

        st.table(pd.DataFrame(ongoing_metrics))

        st.markdown("---")

        # Gantt chart visualization
        st.markdown("### Visual Timeline")

        phases = ['Assessment', 'Design', 'Development', 'Deployment']
        colors_gantt = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']

        fig_gantt = go.Figure()

        current_week = 0
        for i, (phase, duration, color) in enumerate(zip(phases, phase_durations, colors_gantt)):
            fig_gantt.add_trace(go.Bar(
                y=[phase],
                x=[duration],
                orientation='h',
                name=phase,
                marker_color=color,
                text=f"Week {current_week + 1}-{current_week + duration}",
                textposition='inside',
                hovertemplate=f"<b>{phase}</b><br>Duration: {duration} weeks<br>Weeks {current_week + 1}-{current_week + duration}<extra></extra>"
            ))
            current_week += duration

        fig_gantt.update_layout(
            title=f"A2A Implementation Timeline ({total_weeks} weeks)",
            xaxis_title="Duration (weeks)",
            yaxis_title="Phase",
            height=300,
            showlegend=False,
            barmode='stack'
        )

        st.plotly_chart(fig_gantt, use_container_width=True)

        st.markdown("---")

        # Team allocation
        st.markdown("### Recommended Team Structure")

        if team_size >= 6:
            team_structure = """
            **Core Team (Full Project):**
            - Project Manager (1) - Overall coordination
            - AI/ML Engineer (2) - Technical implementation
            - Domain Expert (1) - Requirements and validation
            - Governance/Compliance Lead (1) - Regulatory alignment
            - Data Scientist (1) - Monitoring and analytics

            **Extended Team (Part-time):**
            - Legal counsel - Regulatory review
            - Security expert - Security assessment
            - UX designer - Interface design
            """
        elif team_size >= 4:
            team_structure = """
            **Core Team:**
            - Project Lead (1) - PM + Governance
            - AI/ML Engineer (2) - Technical implementation
            - Domain Expert (1) - Requirements and validation

            **Extended Team (Part-time):**
            - Legal counsel - Regulatory review
            - Data scientist - Analytics support
            """
        else:
            team_structure = """
            **Lean Team:**
            - Project Lead (1) - PM + Governance + Compliance
            - AI/ML Engineer (1-2) - Technical implementation
            - Domain Expert (part-time) - Requirements

            **Note:** Consider augmenting with external consultants for specialized expertise
            """

        st.markdown(team_structure)

        st.markdown("---")

        # Export roadmap
        st.markdown("### Export Roadmap")

        roadmap_content = f"""# HAUL Framework Implementation Roadmap

**Organization:** {org_size}
**AI Maturity:** {ai_maturity}
**Timeline:** {total_weeks} weeks ({urgency})
**Team Size:** {team_size}
**Generated:** {datetime.now().strftime('%Y-%m-%d')}

---

## Phase 1: Assessment & Planning ({phase_durations[0]} weeks)

{chr(10).join('- [ ] ' + task for task in phase1_tasks)}

## Phase 2: Architecture & Design (Weeks {phase_durations[0]+1}-{sum(phase_durations[:2])})

{chr(10).join('- [ ] ' + task for task in phase2_tasks)}

## Phase 3: Development & Integration (Weeks {sum(phase_durations[:2])+1}-{sum(phase_durations[:3])})

{chr(10).join('- [ ] ' + task for task in phase3_tasks)}

## Phase 4: Deployment & Operationalization (Weeks {sum(phase_durations[:3])+1}-{sum(phase_durations)})

{chr(10).join('- [ ] ' + task for task in phase4_tasks)}

## Phase 5: Ongoing Operations

**Continuous monitoring and governance**

---

*Generated by HAUL Framework Toolkit*
"""

        st.download_button(
            label="Download Roadmap (Markdown)",
            data=roadmap_content,
            file_name=f"a2a_roadmap_{datetime.now().strftime('%Y%m%d')}.md",
            mime="text/markdown"
        )

def show_compliance():
    st.title("⚖️ Regulatory Compliance Checker")

    st.markdown("""
    Check your A2A implementation against relevant regulatory frameworks and standards.
    """)

    # Jurisdiction and domain selection
    col1, col2 = st.columns(2)

    with col1:
        jurisdiction = st.multiselect(
            "Select Jurisdictions:",
            ["United States", "European Union", "United Kingdom", "Canada", "Australia", "Global/Multi-jurisdictional"]
        )

    with col2:
        domain_compliance = st.multiselect(
            "Select Industry Domains:",
            ["Healthcare", "Banking & Finance", "Insurance", "Retail", "Human Resources", "Legal Services"]
        )

    st.markdown("---")

    if jurisdiction and domain_compliance:
        st.markdown("## Applicable Regulations")

        # Build regulatory framework list
        regulations = []

        if "United States" in jurisdiction:
            if "Healthcare" in domain_compliance:
                regulations.append({
                    'regulation': 'HIPAA (Health Insurance Portability and Accountability Act)',
                    'jurisdiction': 'US',
                    'domain': 'Healthcare',
                    'key_requirements': [
                        'Privacy and security of protected health information (PHI)',
                        'Patient consent for data use',
                        'Audit trail requirements',
                        'Access controls and authorization'
                    ]
                })
                regulations.append({
                    'regulation': 'FDA Predetermined Change Control Plans (PCCP)',
                    'jurisdiction': 'US',
                    'domain': 'Healthcare',
                    'key_requirements': [
                        'Pre-specified modification protocols',
                        'Algorithm change management',
                        'Performance monitoring',
                        'Real-world performance tracking'
                    ]
                })

            if "Banking & Finance" in domain_compliance:
                regulations.append({
                    'regulation': 'Equal Credit Opportunity Act (ECOA)',
                    'jurisdiction': 'US',
                    'domain': 'Banking',
                    'key_requirements': [
                        'Non-discrimination in lending',
                        'Adverse action notices',
                        'Explainability of credit decisions',
                        'Monitoring for disparate impact'
                    ]
                })
                regulations.append({
                    'regulation': 'Fair Credit Reporting Act (FCRA)',
                    'jurisdiction': 'US',
                    'domain': 'Banking',
                    'key_requirements': [
                        'Accuracy of credit information',
                        'Consumer access to credit reports',
                        'Dispute resolution procedures',
                        'Permissible purposes for credit checks'
                    ]
                })

            if "Retail" in domain_compliance:
                regulations.append({
                    'regulation': 'State Algorithmic Pricing Laws',
                    'jurisdiction': 'US (State-level)',
                    'domain': 'Retail',
                    'key_requirements': [
                        'Price discrimination disclosure (24 states)',
                        'Dynamic pricing transparency',
                        'Prevention of discriminatory pricing',
                        'Consumer notification requirements'
                    ]
                })

        if "European Union" in jurisdiction:
            regulations.append({
                'regulation': 'General Data Protection Regulation (GDPR)',
                'jurisdiction': 'EU',
                'domain': 'All',
                'key_requirements': [
                    'Data protection by design and default',
                    'Right to explanation for automated decisions (Article 22)',
                    'Data minimization and purpose limitation',
                    'Consent and data subject rights'
                ]
            })
            regulations.append({
                'regulation': 'AI Act (proposed/enacted)',
                'jurisdiction': 'EU',
                'domain': 'All',
                'key_requirements': [
                    'Risk-based classification (unacceptable, high, limited, minimal)',
                    'High-risk AI system requirements (transparency, human oversight)',
                    'Conformity assessments',
                    'Post-market monitoring'
                ]
            })

        if "United Kingdom" in jurisdiction:
            regulations.append({
                'regulation': 'UK GDPR',
                'jurisdiction': 'UK',
                'domain': 'All',
                'key_requirements': [
                    'Similar to EU GDPR',
                    'Data protection impact assessments',
                    'Explainability for automated decisions',
                    'ICO (Information Commissioner\'s Office) guidance'
                ]
            })

        # Display regulations
        for reg in regulations:
            with st.expander(f"📋 {reg['regulation']}", expanded=True):
                st.markdown(f"**Jurisdiction:** {reg['jurisdiction']}")
                st.markdown(f"**Domain:** {reg['domain']}")
                st.markdown("**Key Requirements:**")
                for req in reg['key_requirements']:
                    st.markdown(f"- {req}")

        st.markdown("---")

        # Compliance checklist
        st.markdown("## HAUL Framework Compliance Alignment")

        st.markdown("""
        The A2A framework includes features designed to support regulatory compliance.
        Use this checklist to verify your implementation:
        """)

        compliance_items = [
            {
                'Category': 'Human Oversight',
                'Requirement': 'Meaningful human oversight of automated decisions',
                'A2A Support': 'Principle 1: Separation of Speed and Authority',
                'Status': st.checkbox('Human oversight implemented', key='c1')
            },
            {
                'Category': 'Explainability',
                'Requirement': 'Explanations for automated decisions',
                'A2A Support': 'Principle 3: Contextual Explainability',
                'Status': st.checkbox('Explanation system deployed', key='c2')
            },
            {
                'Category': 'Audit Trail',
                'Requirement': 'Decision logging and audit capability',
                'A2A Support': 'Behavioral Regulation monitoring + audit logs',
                'Status': st.checkbox('Audit trail active', key='c3')
            },
            {
                'Category': 'Non-Discrimination',
                'Requirement': 'Prevention of discriminatory outcomes',
                'A2A Support': 'Human review of edge cases, bias monitoring',
                'Status': st.checkbox('Bias monitoring in place', key='c4')
            },
            {
                'Category': 'Data Protection',
                'Requirement': 'Privacy and data security',
                'A2A Support': 'Data minimization in explanations, access controls',
                'Status': st.checkbox('Data protection measures active', key='c5')
            },
            {
                'Category': 'Model Governance',
                'Requirement': 'Controlled model updates and changes',
                'A2A Support': 'Principle 4: Behavioral Regulation for drift/degradation',
                'Status': st.checkbox('Model governance established', key='c6')
            },
            {
                'Category': 'Transparency',
                'Requirement': 'Disclosure of AI use in decision-making',
                'A2A Support': 'Explicit AI/human role separation',
                'Status': st.checkbox('AI use disclosed to stakeholders', key='c7')
            },
            {
                'Category': 'Accountability',
                'Requirement': 'Clear responsibility for AI decisions',
                'A2A Support': 'Human authority principle, escalation protocols',
                'Status': st.checkbox('Accountability framework defined', key='c8')
            },
            {
                'Category': 'Performance Monitoring',
                'Requirement': 'Ongoing monitoring of AI system performance',
                'A2A Support': 'Leading indicator dashboard, near-miss tracking',
                'Status': st.checkbox('Continuous monitoring active', key='c9')
            },
            {
                'Category': 'Incident Response',
                'Requirement': 'Procedures for handling AI failures',
                'A2A Support': 'Escalation protocols, human override capability',
                'Status': st.checkbox('Incident response plan in place', key='c10')
            }
        ]

        compliance_df = pd.DataFrame([
            {
                'Category': item['Category'],
                'Regulatory Requirement': item['Requirement'],
                'HAUL Framework Support': item['A2A Support'],
                'Implemented': '✓' if item['Status'] else '○'
            }
            for item in compliance_items
        ])

        st.dataframe(compliance_df, use_container_width=True, hide_index=True)

        # Compliance score
        implemented_count = sum(1 for item in compliance_items if item['Status'])
        total_count = len(compliance_items)
        compliance_pct = (implemented_count / total_count) * 100

        st.markdown("---")

        col_comp1, col_comp2, col_comp3 = st.columns(3)

        with col_comp1:
            st.metric("Compliance Score", f"{compliance_pct:.0f}%")

        with col_comp2:
            st.metric("Items Implemented", f"{implemented_count}/{total_count}")

        with col_comp3:
            if compliance_pct >= 90:
                status = "✓ Strong"
                color = "#2ecc71"
            elif compliance_pct >= 70:
                status = "○ Moderate"
                color = "#f39c12"
            else:
                status = "⚠ Needs Improvement"
                color = "#e74c3c"

            st.markdown(f"<h3 style='color: {color};'>{status}</h3>", unsafe_allow_html=True)

        st.markdown("---")

        # Recommendations
        st.markdown("## Compliance Recommendations")

        if compliance_pct < 100:
            st.warning("The following items need attention to achieve full compliance:")

            for item in compliance_items:
                if not item['Status']:
                    st.markdown(f"""
                    **{item['Category']}**
                    - Requirement: {item['Requirement']}
                    - A2A Support: {item['A2A Support']}
                    """)
        else:
            st.success("✓ All compliance items implemented. Continue monitoring for ongoing compliance.")

        st.markdown("---")

        # Documentation requirements
        st.markdown("## Required Documentation")

        st.markdown("""
        To demonstrate compliance, maintain the following documentation:

        1. **Governance Documentation**
           - AI system inventory and risk classification
           - Decision-making process flowcharts
           - Human oversight procedures
           - Escalation protocols

        2. **Technical Documentation**
           - Model architecture and training data
           - Performance metrics and validation results
           - Data drift monitoring procedures
           - Bias testing and mitigation strategies

        3. **Operational Documentation**
           - Standard operating procedures (SOPs)
           - User training materials
           - Incident response playbooks
           - Audit logs and access records

        4. **Compliance Documentation**
           - Regulatory mapping (regulation → implementation)
           - Privacy impact assessments (GDPR/HIPAA)
           - Fairness assessments (ECOA/fair lending)
           - Vendor due diligence (third-party AI)

        5. **Audit and Review Records**
           - Quarterly governance review reports
           - Annual compliance audits
           - External regulatory submissions
           - Continuous monitoring dashboards
        """)

        # Export compliance report
        st.markdown("---")

        compliance_report = f"""# HAUL Framework Compliance Report

**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**Jurisdictions:** {', '.join(jurisdiction)}
**Domains:** {', '.join(domain_compliance)}

---

## Compliance Score: {compliance_pct:.0f}%

Implemented: {implemented_count}/{total_count} items

---

## Applicable Regulations

{chr(10).join(f"### {reg['regulation']}" + chr(10) + f"- Jurisdiction: {reg['jurisdiction']}" + chr(10) + f"- Domain: {reg['domain']}" + chr(10) + "Requirements:" + chr(10) + chr(10).join(f"  - {req}" for req in reg['key_requirements']) for reg in regulations)}

---

## Compliance Checklist

{chr(10).join(f"- [{'x' if item['Status'] else ' '}] **{item['Category']}**: {item['Requirement']}" for item in compliance_items)}

---

*Generated by HAUL Framework Toolkit*
*This report is for informational purposes only and does not constitute legal advice.*
"""

        st.download_button(
            label="Download Compliance Report (Markdown)",
            data=compliance_report,
            file_name=f"a2a_compliance_report_{datetime.now().strftime('%Y%m%d')}.md",
            mime="text/markdown"
        )

def show_resources():
    st.title("📚 Resources & References")

    st.markdown("""
    Additional resources for implementing and understanding the A2A framework.
    """)

    tab1, tab2, tab3, tab4 = st.tabs([
        "Research Papers",
        "Regulatory Guidance",
        "Code Examples",
        "Community"
    ])

    with tab1:
        st.header("Key Research Papers")

        st.markdown("""
        ### Foundational Research

        The A2A framework is grounded in recent empirical research. Key papers include:

        1. **Human-AI Decision Making**
           - Rastogi et al. (2023). "Decision-Making with AI: A Meta-Analysis"
           - Finding: Human-AI combinations perform worse than best-of-either (Hedges' g = -0.23)
           - Implication: Need for structured governance, not just AI assistance

        2. **Explainable AI**
           - Miller (2019). "Explanation in Artificial Intelligence: Insights from the Social Sciences"
           - Finding: Technical transparency ≠ Actionable insight
           - Implication: Domain-specific explanations required

        3. **AI Governance**
           - Shneiderman (2020). "Human-Centered AI"
           - Framework: HCAI principles align with A2A separation of speed/authority

        4. **Regulatory Compliance**
           - ECB (2025). "AI and Machine Learning in Banking"
           - Finding: Zero banks permit self-learning post-deployment
           - Implication: Need governance frameworks for continuous learning

        5. **Behavioral Economics**
           - Kahneman (2011). "Thinking, Fast and Slow"
           - Framework: System 1 (fast/AI) vs System 2 (slow/human deliberation)

        ### Domain-Specific Research

        **Healthcare:**
        - FDA (2023). "Predetermined Change Control Plans for ML Medical Devices"
        - Wong et al. (2021). "External validation of sepsis prediction models"

        **Banking:**
        - Fuster et al. (2022). "Algorithmic Fairness in Mortgage Lending"
        - CFPB (2023). "Fair Lending and AI in Credit Underwriting"

        **Retail:**
        - Competition & Markets Authority (2024). "Algorithmic Pricing Studies"
        - State pricing law compendium (2025)

        ---

        **Full Bibliography:** See framework documentation for 32+ complete citations
        """)

    with tab2:
        st.header("Regulatory Guidance")

        st.markdown("""
        ### United States

        **Cross-Sector:**
        - NIST AI Risk Management Framework (2023)
        - OMB Circular A-130 (Federal AI guidance)
        - FTC Algorithmic Accountability Act considerations

        **Healthcare:**
        - FDA Digital Health Center of Excellence
        - FDA Predetermined Change Control Plans (PCCP) guidance
        - HIPAA Privacy Rule and AI

        **Financial Services:**
        - OCC Model Risk Management (SR 11-7)
        - CFPB Fair Lending guidance
        - ECOA/FCRA compliance for AI

        **Employment:**
        - EEOC AI and Algorithmic Fairness Initiative
        - State AI in hiring laws (IL, MD, NY)

        ### European Union

        - **AI Act** (2024): Risk-based classification, high-risk requirements
        - **GDPR Article 22**: Right to explanation for automated decisions
        - **MDR/IVDR**: Medical device regulations for AI

        ### United Kingdom

        - ICO AI Guidance
        - FCA AI in Financial Services
        - MHRA Software and AI as Medical Devices

        ### International

        - OECD AI Principles
        - ISO/IEC 23894:2023 AI Risk Management
        - IEEE 7000 series (ethics, transparency)

        ---

        **Note:** Regulations evolve rapidly. Consult legal counsel for current requirements.
        """)

    with tab3:
        st.header("Code Examples")

        st.markdown("""
        ### Implementation Patterns

        The following code examples illustrate A2A principles:
        """)

        st.markdown("#### 1. Separation of Speed and Authority")

        st.code("""
class A2ASystem:
    def __init__(self):
        self.ai_layer = AISpeedLayer()
        self.human_layer = HumanAuthorityLayer()

    def process_decision(self, case):
        # AI handles speed: fast assessment
        assessment = self.ai_layer.assess(case)

        # Human retains authority: final decision
        if assessment.confidence > 0.9:
            # High confidence, but still recommend human review
            decision = self.human_layer.quick_review(case, assessment)
        else:
            # Lower confidence, full human review
            decision = self.human_layer.full_review(case, assessment)

        return decision
""", language="python")

        st.markdown("#### 2. Temporal Layering")

        st.code("""
class TemporalLayers:
    def __init__(self):
        self.realtime = RealTimeMonitor()
        self.diagnostic = DiagnosticAssessor()
        self.planning = PlanningOptimizer()

    def monitor_continuous(self, data_stream):
        # Layer 1: Real-time (milliseconds)
        for event in data_stream:
            alert = self.realtime.check_thresholds(event)
            if alert:
                # Layer 2: Diagnostic (seconds to minutes)
                assessment = self.diagnostic.assess_risk(event)
                self.notify_human(alert, assessment)

    def explore_scenarios(self, context):
        # Layer 3: Planning (minutes to hours)
        scenarios = self.planning.generate_scenarios(context)
        return scenarios  # Present to human for strategic choice
""", language="python")

        st.markdown("#### 3. Contextual Explainability")

        st.code("""
class DomainSpecificExplainer:
    def explain_for_clinician(self, prediction, patient_data):
        # Clinical reasoning, not technical details
        return {
            'clinical_indicators': self.extract_clinical_factors(patient_data),
            'reasoning': self.generate_clinical_rationale(prediction),
            'confidence': self.conformal_prediction_interval(prediction),
            'similar_cases': self.find_similar_training_cases(patient_data)
        }

    def explain_for_loan_officer(self, prediction, application):
        # Credit factors, not model internals
        return {
            'credit_factors': self.extract_credit_factors(application),
            'risk_assessment': self.describe_credit_risk(prediction),
            'regulatory_notes': self.check_fair_lending(application),
            'recommended_terms': self.suggest_loan_terms(prediction)
        }
""", language="python")

        st.markdown("#### 4. Behavioral Regulation")

        st.code("""
class BehavioralMonitor:
    def monitor_leading_indicators(self):
        metrics = {
            'confidence_drift': self.detect_confidence_degradation(),
            'data_drift': self.measure_input_distribution_shift(),
            'near_misses': self.count_close_call_events(),
            'override_rate': self.calculate_human_override_frequency()
        }

        # Proactive alerts on leading indicators
        for metric_name, value in metrics.items():
            if self.exceeds_threshold(metric_name, value):
                self.trigger_preventive_review(metric_name, value)

        return metrics

    def detect_confidence_degradation(self):
        recent_confidence = self.get_recent_predictions_confidence()
        baseline_confidence = self.get_baseline_confidence()

        drift = baseline_confidence - recent_confidence
        return drift  # Alert if drift > threshold
""", language="python")

        st.markdown("---")

        st.info("""
        **Full Code Repository:** Coming soon on GitHub
        Star the repository for updates and contributions
        """)

    with tab4:
        st.header("Community & Support")

        st.markdown("""
        ### Get Involved

        **Research Team:**
        - Dr. Himanshu Joshi (COHUMAIN Labs, UT Austin)
          - Email: hj@himanshujoshi.ai
          - Focus: AI governance, human-AI collaboration

        - Dr. Smrite Goudhaman (Independent Researcher)
          - Email: smritegoudhaman@gmail.com
          - Focus: Algorithmic accountability, fairness

        ### Upcoming Events

        - **AAAI 2026 Workshop on AI Governance**
          - Paper presentation and framework discussion
          - Date: TBD

        ### Contribute

        The A2A framework is open for community contribution:

        - **Use Case Examples:** Share your implementation stories
        - **Code Contributions:** Improve toolkit functionality
        - **Research Collaboration:** Empirical validation studies
        - **Regulatory Mapping:** Help map framework to emerging regulations

        ### Citation

        If you use the A2A framework in your work, please cite:

        ```
        Joshi, H., & Goudhaman, S. (2026). From Human-Accountable Unified Layering:
        A Human-in-the-Loop Governance Framework for AI Decision Systems.
        AAAI 2026 Workshop on AI Governance.
        ```

        **License:** CC BY 4.0 (Creative Commons Attribution)

        ### Feedback

        We welcome feedback on the framework and this toolkit:
        - Framework improvements
        - Toolkit feature requests
        - Bug reports
        - Use case contributions

        **Contact:** hj@himanshujoshi.ai
        """)

        st.markdown("---")

        st.success("""
        **Thank you for exploring the HAUL Framework!**

        We believe responsible AI governance requires structured frameworks that separate
        AI speed optimization from human authority, layer decision-making temporally,
        provide contextual explanations, and monitor behavioral leading indicators.

        Let's build AI systems that are both powerful and accountable.
        """)

# Main routing
if st.session_state.page == 'home':
    show_home()
elif st.session_state.page == 'framework':
    show_framework()
elif st.session_state.page == 'decision_boundary':
    show_decision_boundary()
elif st.session_state.page == 'risk_assessment':
    show_risk_assessment()
elif st.session_state.page == 'use_case':
    show_use_case()
elif st.session_state.page == 'metrics':
    show_metrics()
elif st.session_state.page == 'roadmap':
    show_roadmap()
elif st.session_state.page == 'compliance':
    show_compliance()
elif st.session_state.page == 'resources':
    show_resources()

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; padding: 2rem;">
    <p><strong>HAUL Framework Toolkit</strong> | Version 1.0</p>
    <p>Human-Accountable Unified Layering: Human-in-the-Loop Governance for AI</p>
    <p>© 2026 COHUMAIN Labs | CC BY 4.0 License</p>
</div>
""", unsafe_allow_html=True)
