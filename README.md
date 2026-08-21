# 🛡️ DAARG — Adaptive AI Risk Governance

> An interactive AI governance prototype that translates AI system characteristics into a **risk score, governance decision, and recommended safeguards**.

🌐 **[Try the Live Application →](https://daarg-risk-governance-ali-amalie-emina-group4.streamlit.app)**

DAARG explores how different governance approaches can lead to different decisions for the **same AI system**.

Built with **Python and Streamlit**, the prototype turns AI governance principles into an interactive decision-support tool.

---

## 🎯 What It Does

Users assess an AI system across six risk dimensions:

- Impact severity
- Scale of deployment
- Irreversibility of harm
- Autonomy
- Opacity / auditability
- Human oversight

The system then transforms these inputs into:

```text
AI System
    ↓
Risk Assessment
    ↓
Weighted Risk Score
    ↓
Governance Framework
    ↓
Governance Decision
    ↓
Recommended Safeguards
```

---

## ✨ What We Built

- Designed a structured **AI risk assessment framework**
- Converted qualitative risk factors into a weighted **0–10 risk score**
- Added red-flag logic for high-risk combinations
- Implemented three governance approaches: **Reactive, Precautionary, and Adaptive**
- Built framework-specific decision thresholds
- Translated risk levels into concrete governance controls
- Added human oversight, auditing, monitoring and red-teaming requirements
- Built framework comparison and risk visualisation
- Developed and deployed the solution as an interactive **Streamlit application**

---

## ⚙️ Risk & Governance Engine

The system combines weighted risk scoring with rule-based governance logic.

| Risk Dimension | Weight |
|---|---:|
| Impact Severity | 25% |
| Irreversibility | 25% |
| Scale | 20% |
| Autonomy | 15% |
| Opacity | 10% |
| Weak Human Oversight | 5% |

The resulting risk score is evaluated differently depending on the selected governance framework:

```text
                 AI Risk Score
                       │
          ┌────────────┼────────────┐
          ▼            ▼            ▼
      Reactive   Precautionary   Adaptive
          │            │            │
          └────────────┼────────────┘
                       ▼
             Governance Decision
                       ↓
             Required Safeguards
```

Recommended safeguards can include **human-in-the-loop controls, independent audits, continuous monitoring, incident reporting, red-team testing, logging, and rollback plans**.

---

## 🛠️ Tech Stack

| Area | Technologies |
|---|---|
| **Application** | Python, Streamlit |
| **Data Handling** | Pandas |
| **Risk Modelling** | Weighted scoring, rule-based decision logic |
| **Deployment** | Streamlit Community Cloud |
| **Development** | Git, GitHub |

---

## 🖥️ Live Prototype

The deployed application allows users to configure an AI system, assess its risk characteristics, compare governance approaches, and explore the resulting safeguards.

🌐 **[Open DAARG →](https://daarg-risk-governance-ali-amalie-emina-group4.streamlit.app)**

---

## 🎯 Skills Demonstrated

`Responsible AI` · `AI Governance` · `Risk Assessment` · `Python` · `Streamlit` · `Decision Support` · `Human-in-the-Loop`

---

## 💡 Key Takeaway

DAARG demonstrates how **AI governance principles can be translated into executable decision logic** — turning risk characteristics, governance thresholds, and safeguards into a working interactive system.

---

### 👥 Project Context

Developed as a group project at **Aalborg University**.

**Group 4:**  
Ali Moghadas · Amalie Hougaard Lang · Emina Gracanin
