\# 3REX – Predictive Maintenance of Distribution Transformers



\## 1. Project Overview



3REX is a predictive maintenance decision-support prototype developed for the Odisha Energy Innovation Hackathon 2027 – Problem Statement 4.



The application analyses historical maintenance notifications and generates a ranked list of candidate maintenance entities for inspection prioritisation.



It uses historical breakdown, corrective and preventive maintenance activity to calculate a transparent priority score.



\*\*Important:\*\* The current prototype produces a historical-maintenance-based priority ranking. It does not claim to provide calibrated transformer failure probabilities.



\## 2. Key Features



\- Historical maintenance data analysis.

\- Breakdown, corrective and preventive maintenance aggregation.

\- Recency-based scoring.

\- HIGH, MEDIUM and LOW priority classification.

\- Inspection recommendations.

\- CSV output for maintenance planning.

\- Streamlit dashboard.

\- Automated tests using pytest.



\## 3. Technology Stack



\- Language: Python 3.14.3

\- Data processing: pandas, NumPy

\- Machine learning libraries available in the environment: scikit-learn, XGBoost

\- Dashboard: Streamlit

\- Testing: pytest

\- Data format: Parquet and CSV



\## 4. Project Structure



```text

3REX\_Predictive\_Maintenance/

│

├── app/

│   └── dashboard.py

│

├── src/

│   ├── data\_loader.py

│   └── risk\_engine.py

│

├── tests/

│   ├── test\_risk\_engine.py

│   └── test\_risk\_rankings.py

│

├── data/

│   ├── raw/

│   └── processed/

│

├── models/

├── requirements.txt

├── README.md

├── LICENSE

└── .gitignore

```



\## 5. Installation



Create and activate a Python virtual environment:



```bash

python -m venv .venv

```



Windows PowerShell:



```powershell

.\\.venv\\Scripts\\Activate.ps1

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\## 6. Dataset Access



The prototype accesses the challenge dataset through the authorised dataset manifest.



The manifest URL must be supplied locally through the environment variable:



```powershell

$env:OEIH\_MANIFEST\_URL = "YOUR\_AUTHORISED\_MANIFEST\_URL"

```



Do not commit private dataset URLs, credentials, challenge data or raw data files to GitHub.



\## 7. Running the Risk Engine



From the project root:



```bash

python src/risk\_engine.py

```



The generated ranking file is:



```text

data/processed/risk\_rankings.csv

```



\## 8. Running the Dashboard



```bash

streamlit run app/dashboard.py --server.port 8502

```



Open the local address displayed in the terminal.



\## 9. Running Automated Tests



```bash

python -m pytest -v

```



The current development environment passes 12 automated tests covering ranking output, candidate coverage, score validity, priority labels and recommendations.



These tests verify application behaviour and output integrity; they do not establish predictive accuracy.



\## 10. Methodology



The current risk-priority score uses historical maintenance activity:



\- Breakdown maintenance count.

\- Corrective maintenance count.

\- Preventive maintenance count.

\- Days since the last recorded maintenance event.



The score is a transparent prioritisation heuristic, not a calibrated probability of failure.



\## 11. Limitations



\- Maintenance identifiers are not verified transformer identifiers.

\- Historical maintenance activity does not independently establish future failure.

\- The available dataset does not provide a complete transformer-level failure register.

\- Human review and approval are required before maintenance decisions.

\- Further field validation and additional operational data are required before deployment.



\## 12. Responsible Use



The prototype is intended for maintenance decision support. It should not independently trigger maintenance or replacement decisions.



Challenge data must remain private and must not be included in the public repository or demonstration materials.



\## 13. Licence



This project is released under the MIT License, subject to the hackathon's dataset and submission restrictions.



\## 14. Declaration



Third-party libraries and development tools are acknowledged in the project dependencies. Any AI tools used during development should be declared in the final hackathon submission.
