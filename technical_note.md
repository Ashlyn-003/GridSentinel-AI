\# 3REX – Technical Note

\## Predictive Maintenance of Distribution Transformers



\### 1. Problem Understanding

Distribution transformer failures can interrupt electricity supply and increase maintenance costs. Utilities need a way to prioritise transformers for inspection using available maintenance history.



\### 2. Proposed Solution

3REX is a risk-prioritisation decision-support prototype. It analyses historical maintenance notifications, assigns risk scores to candidate transformers and recommends maintenance priorities.



The system provides three categories:

\- HIGH – Priority inspection.

\- MEDIUM – Planned inspection.

\- LOW – Routine monitoring.



\### 3. System Architecture

Historical maintenance notifications → Data processing → Historical risk scoring → Risk ranking → Maintenance recommendations → Streamlit dashboard.



A separate TF-IDF and Logistic Regression model classifies historical maintenance notifications into corrective/breakdown versus preventive categories.



\### 4. Methodology

The transformer-level heuristic uses historical breakdown, corrective and preventive notification counts, along with recency of maintenance.



The scoring formula is:



Risk Score = (5 × Breakdown Count) + (3 × Corrective Count) + (0.3 × Preventive Count) + Recency Adjustment.



The highest-scoring candidates receive higher inspection priority. These scores are relative prioritisation scores, not calibrated probabilities of failure.



\### 5. Validation Results

The temporal validation used historical training notifications and April–May 2026 validation notifications.



\- Transformers evaluated: 161

\- Positive cases: 25

\- Negative cases: 136

\- ROC-AUC: 0.6975

\- Average Precision: 0.3177

\- Top 10% precision: 0.50

\- Top 10% recall: 0.32



The baseline expected Average Precision for random ranking is approximately 0.155, based on the validation positive-class prevalence.



The results are preliminary and should be interpreted in light of the small validation sample.



\### 6. Candidate Ranking

The prototype generated rankings for 329 candidate transformers:

\- HIGH: 33

\- MEDIUM: 66

\- LOW: 230



These are relative risk bands produced by the historical scoring method.



\### 7. Limitations

\- No direct transformer failure register is available.

\- Detailed electrical, thermal and oil-condition measurements are unavailable.

\- Some maintenance identifiers are missing.

\- The available data does not support calibrated failure probabilities.

\- Further validation using operational outcomes is required.



\### 8. Deployment and Scalability

The prototype uses Python, Pandas, Scikit-learn and Streamlit. It can be extended to additional utility datasets and integrated into maintenance workflows after validation and approval.



\### 9. Security and Responsible Use

Challenge data and individual records must remain confidential. The prototype is intended to assist authorised utility personnel. Final maintenance decisions require human approval.



\### 10. Business Case

The proposed users are electricity distribution utilities. A potential subscription or annual enterprise licensing model could support deployment. Actual costs, savings, ROI, IRR and payback require utility-specific operational and financial data and have not yet been established.



\### 11. AI and Third-Party Tools

The prototype uses Scikit-learn, TF-IDF, Logistic Regression, Pandas, NumPy and Streamlit. AI-assisted development tools should be declared in the final submission according to the hackathon rules.
