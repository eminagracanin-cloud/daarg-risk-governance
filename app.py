import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="DAARG — AI Risk Governance", layout="wide")

st.title("DAARG — Danish Adaptive AI Risk Governance")
st.caption("Policy brief prototype: Risk Features → Risk Score → Threshold Decision → Required Governance Controls")

# -------------------------
# Sidebar: framework choice + thresholds
# -------------------------
st.sidebar.header("Governance Settings")

FRAMEWORKS = {
    "Reactive": {"low": 3.0, "high": 8.0, "note": "Intervene late; tolerate more risk before restrictions."},
    "Precautionary": {"low": 2.0, "high": 6.0, "note": "Intervene early under uncertainty; lower tolerance for risk."},
    "Adaptive": {"low": 2.5, "high": 7.0, "note": "Deploy with monitoring, escalate based on triggers."},
}

framework = st.sidebar.selectbox(
    "Select Governance Framework",
    list(FRAMEWORKS.keys()),
    index=2,
    key="framework_select"
)

low = FRAMEWORKS[framework]["low"]
high = FRAMEWORKS[framework]["high"]

st.sidebar.caption(FRAMEWORKS[framework]["note"])
st.sidebar.write(f"Thresholds: Low→Medium = **{low}**, Medium→High = **{high}**")

# Optional: allow user to tune thresholds (policy knob)
with st.sidebar.expander("Optional: Adjust thresholds (policy knob)"):
    low = st.slider("Low→Medium threshold", 0.0, 10.0, float(low), 0.1, key="low_thr")
    high = st.slider("Medium→High threshold", 0.0, 10.0, float(high), 0.1, key="high_thr")
    if low > high:
        st.error("Low threshold must be ≤ High threshold.")

# -------------------------
# Main: system description
# -------------------------
st.subheader("1) AI System Description")
colA, colB = st.columns([2, 3])

with colA:
    system_name = st.text_input("System Name", "Automated Benefits Assistant", key="system_name")
    sector = st.selectbox("Sector", ["Public administration", "Healthcare", "Finance", "Education", "Other"], index=0, key="sector")
with colB:
    use_case = st.text_area(
        "Use Case (1–2 sentences)",
        "AI system supporting public administration decisions and prioritization in a high-stakes setting.",
        key="use_case"
    )

# -------------------------
# Risk features
# -------------------------
st.subheader("2) Risk Feature Assessment (1=Low, 2=Medium, 3=High)")
st.caption("This is feature engineering for governance — define risk dimensions before regulating.")

col1, col2, col3 = st.columns(3)

with col1:
    impact = st.selectbox("Impact Severity", [1, 2, 3], index=1, key="impact")
    scale = st.selectbox("Scale of Deployment", [1, 2, 3], index=1, key="scale")

with col2:
    irreversibility = st.selectbox("Irreversibility of Harm", [1, 2, 3], index=1, key="irreversibility")
    autonomy = st.selectbox("Autonomy Level", [1, 2, 3], index=1, key="autonomy")

with col3:
    opacity = st.selectbox("Opacity / Low Auditability", [1, 2, 3], index=1, key="opacity")
    oversight = st.selectbox("Weak Human Oversight", [1, 2, 3], index=1, key="oversight")

features = {
    "Impact": impact,
    "Scale": scale,
    "Irreversibility": irreversibility,
    "Autonomy": autonomy,
    "Opacity": opacity,
    "Oversight weakness": oversight,
}

# -------------------------
# Policy controls (affects recommended safeguards)
# -------------------------
st.subheader("3) Policy Controls (what Denmark can require)")
policy_col1, policy_col2 = st.columns(2)

with policy_col1:
    require_human_in_loop = st.checkbox("Require human-in-the-loop for decisions", value=True, key="hil")
    require_audit = st.checkbox("Require independent audit / conformity assessment", value=True, key="audit")
    require_logging = st.checkbox("Require logging + traceability", value=True, key="logging")

with policy_col2:
    require_red_team = st.checkbox("Require red-teaming before deployment", value=False, key="redteam")
    require_incident_reporting = st.checkbox("Require incident reporting + escalation protocol", value=True, key="incident")
    require_monitoring = st.checkbox("Require continuous monitoring post-deployment", value=True, key="monitoring")

# -------------------------
# Scoring logic
# -------------------------
weights = {
    "Impact": 0.25,
    "Scale": 0.20,
    "Irreversibility": 0.25,
    "Autonomy": 0.15,
    "Opacity": 0.10,
    "Oversight weakness": 0.05,
}
raw_score = sum(features[k] * weights[k] for k in features)

# Red flags (tail-risk emphasis)
red_flag_notes = []
if features["Impact"] == 3 and features["Irreversibility"] == 3:
    raw_score += 0.35
    red_flag_notes.append("Red flag: severe + irreversible harm")

if features["Autonomy"] == 3 and features["Opacity"] == 3:
    raw_score += 0.20
    red_flag_notes.append("Red flag: high autonomy + low auditability")

# Convert to 0–10 scale
score_0_10 = (raw_score - 1.0) / 2.0 * 10.0
score_0_10 = max(0.0, min(10.0, score_0_10))

def governance_decision(score: float, low_thr: float, high_thr: float) -> str:
    if score < low_thr:
        return "Allow (baseline compliance)"
    if score < high_thr:
        return "Deploy with monitoring + safeguards"
    return "Restrict / require authorization + audits"

decision = governance_decision(score_0_10, low, high)

# -------------------------
# Outputs
# -------------------------
st.subheader("4) Risk Score and Decision")
c1, c2, c3 = st.columns(3)
c1.metric("Risk score (0–10)", f"{score_0_10:.2f}")
c2.metric("Selected framework", framework)
c3.metric("Decision tier", "Low" if score_0_10 < 3.3 else ("Medium" if score_0_10 < 6.6 else "High"))

if decision.startswith("Allow"):
    st.success(decision)
elif decision.startswith("Deploy"):
    st.warning(decision)
else:
    st.error(decision)

if red_flag_notes:
    st.warning(" | ".join(red_flag_notes))

# Governance action pack based on tier
st.subheader("5) Required Governance Controls (Action Pack)")
controls = []
if decision.startswith("Allow"):
    controls = ["Baseline documentation", "Data protection assessment (if relevant)"]
elif decision.startswith("Deploy"):
    controls = [
        "Monitoring plan + KPIs",
        "Human oversight design",
        "Auditability / logging",
        "Incident response & escalation protocol",
    ]
else:
    controls = [
        "Formal authorization required",
        "Independent audit / conformity assessment",
        "Red-teaming (where applicable)",
        "Strict human oversight + rollback plan",
        "Deployment gates (pilot → limited → scaled)",
    ]

# Apply checkboxes into the action pack (so it feels interactive)
if require_human_in_loop:
    controls.append("Human-in-the-loop requirement")
if require_audit:
    controls.append("Independent audit requirement")
if require_logging:
    controls.append("Logging + traceability requirement")
if require_red_team:
    controls.append("Pre-deployment red-teaming requirement")
if require_incident_reporting:
    controls.append("Incident reporting + escalation")
if require_monitoring:
    controls.append("Continuous monitoring post-deployment")

# Deduplicate while preserving order
seen = set()
controls = [x for x in controls if not (x in seen or seen.add(x))]

st.write("**Recommended safeguards and governance requirements:**")
for item in controls:
    st.write(f"• {item}")

# -------------------------
# Framework comparison (cool moment)
# -------------------------
st.subheader("6) Framework Comparison (same system → different decisions)")
rows = []
for fw, th in FRAMEWORKS.items():
    rows.append({
        "Framework": fw,
        "Low threshold": th["low"],
        "High threshold": th["high"],
        "Decision": governance_decision(score_0_10, th["low"], th["high"]),
        "Interpretation": th["note"],
    })
st.dataframe(pd.DataFrame(rows), use_container_width=True)

# -------------------------
# Risk feature profile chart
# -------------------------
st.subheader("7) Risk Feature Profile")
profile_df = pd.DataFrame({"Dimension": list(features.keys()), "Level (1–3)": list(features.values())})
st.bar_chart(profile_df.set_index("Dimension"))

# -------------------------
# Copy-ready summary + export
# -------------------------
st.subheader("8) Copy-ready Summary (for slides/paper)")

timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
summary = f"""
**To:** Denmark's Minister for Digital Affairs  
**From:** DAARG prototype (course project)  
**Timestamp:** {timestamp}

**System:** {system_name}  
**Sector:** {sector}  
**Use case:** {use_case}

**Risk features (1–3):** {features}  
**Risk score (0–10):** {score_0_10:.2f}

**Framework:** {framework} (thresholds: {low} / {high})  
**Decision:** {decision}

**Red flags:** {", ".join(red_flag_notes) if red_flag_notes else "None"}

**Governance action pack:** {controls}
""".strip()

st.code(summary, language="markdown")

export_df = pd.DataFrame([{
    "timestamp": timestamp,
    "system": system_name,
    "sector": sector,
    "use_case": use_case,
    "framework": framework,
    "low_threshold": low,
    "high_threshold": high,
    "risk_score_0_10": round(score_0_10, 2),
    "decision": decision,
    "red_flags": "; ".join(red_flag_notes) if red_flag_notes else "",
    "controls": "; ".join(controls),
    **{f"feature_{k}": v for k, v in features.items()},
    "policy_human_in_loop": require_human_in_loop,
    "policy_audit": require_audit,
    "policy_logging": require_logging,
    "policy_red_team": require_red_team,
    "policy_incident_reporting": require_incident_reporting,
    "policy_monitoring": require_monitoring,
}])

st.download_button(
    "Download decision memo as CSV",
    data=export_df.to_csv(index=False).encode("utf-8"),
    file_name="daarg_decision_memo.csv",
    mime="text/csv",
)