# Sales Analytics Workbench

A comprehensive six-module locally run Streamlit web application designed for business intelligence and data analytics.

---

## 1. Application Overview & Modules

The workbench implements an end-to-end analytical workflow across six core modules:

1. **Home** (`app/pages/00_home.py`):
   - Application landing page with navigation guidance and system status.
   - Quick access to demo dataset loading and module overview.

2. **Module 1 — Data Immersion & Wrangling** (`app/pages/01_data_immersion.py`):
   - Multi-format dataset ingestion (CSV, XLSX) with encoding fallbacks and size boundaries.
   - Dataset preview with configurable row slider.
   - Automated profiling (shape, memory, null rates, duplicate rows, data type anomaly detection).
   - Non-mutating data cleaning pipeline (missing value strategies, duplicate removal, type coercion, date normalization).
   - Business rule validation and cleaned dataset export (CSV, XLSX).

3. **Module 2 — Exploratory Data Analysis & BI Dashboard** (`app/pages/02_eda_bi.py`):
   - Dynamic executive KPI cards (Total Revenue, Total Orders, Average Order Value, Total Quantity).
   - Interactive Plotly visualizations (Revenue by Category, Monthly Trend, Revenue by City, Correlation Heatmap).
   - Descriptive statistics and categorical frequency distribution tables.
   - Multi-dimensional sidebar filters.

4. **Module 3 — SQL Analysis & Engine Security** (`app/pages/03_sql_analysis.py`):
   - In-memory SQLite database lifecycle with runtime data ingestion.
   - Predefined business queries catalog addressing key analytical questions.
   - Custom SQL query editor with engine-level authorizer enforcing SELECT-only policy, single-statement restriction, and resource limits.

5. **Module 4 — Power BI Showcase** (`app/pages/04_power_bi.py`)

6. **Module 5 — Statistical Validation** (`app/pages/05_statistical_validation.py`):
   - Welch's independent two-sample t-test comparing sales across demographic cohorts.
   - Computed t-statistic, two-tailed p-value, Welch-Satterthwaite degrees of freedom, and manual 95% confidence intervals.
   - Robust guardrails for small sample sizes, missing data, and zero variance.
   - Plain-language business interpretation with sampling variation caveats.

---

## 2. Prerequisites & Environment

The workbench is locally verified on **Python 3.14.7** on Windows 11 / x86_64. No minimum Python version is formally guaranteed beyond compatibility with the pinned dependency stack:

- **Runtime Dependencies** (`requirements.txt`):
  - `streamlit==1.49.1`
  - `pandas==2.3.3`
  - `numpy==2.5.5`
  - `plotly==7.1.0`
  - `scipy==1.18.1`
  - `openpyxl==3.1.5`

- **Development & QA Tooling** (`requirements-dev.txt`):
  - `pytest==9.2.0`
  - `ruff==0.17.5`
  - `black==26.10.1`

---

## 3. Setup Instructions

Clone the repository and set up a virtual environment:

### Windows (PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### macOS / Linux (POSIX Bash)
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

---

## 4. Synthetic Demo Data Generation

The application includes a deterministic synthetic dataset generator for offline evaluation and testing without authentic student or customer records:

```powershell
python scripts/generate_demo_data.py
```

- Generates 60 deterministic records adhering to the canonical 12-column schema at `data/raw/synthetic_demo_dataset.xlsx`.
- Enforces strict fail-closed path guards that refuse writes targeting or resolving to the reserved authentic dataset path (`data/raw/internship_dataset.xlsx`).
- `.xlsx` and `.csv` files are ignored by the corresponding Git ignore patterns.
- **Note:** Re-running this command will overwrite the existing synthetic data file.

---

## 5. Running the Application

Launch the Streamlit web interface using the existing virtual environment:

### Windows (PowerShell)
```powershell
.venv\Scripts\python.exe -m streamlit run app/main.py
```

### Windows (Git Bash)
```bash
./.venv/Scripts/python.exe -m streamlit run app/main.py
```

### macOS / Linux (POSIX Bash)
```bash
.venv/bin/python -m streamlit run app/main.py
```

Once running, navigate to **Module 1 (Data Immersion & Wrangling)** and click **"Load Synthetic Demo Dataset"** or upload your own CSV/XLSX file.

---

## 6. Running Tests

The test suite requires setting `PYTHONPATH` to the repository root because `pyproject.toml` does not contain a pytest `pythonpath` configuration:

### Windows (PowerShell)
```powershell
$env:PYTHONPATH="."
.venv\Scripts\python.exe -m pytest tests -q
```

### macOS / Linux (POSIX Bash)
```bash
PYTHONPATH=. .venv/bin/python -m pytest tests -q
```

**Latest test results:** 258 passed, 1 skipped.

---

## 7. WCAG Contrast Audit Utility

The repository includes a WCAG 2.1 contrast audit utility for predefined color-pair contrast checks:

```powershell
.venv\Scripts\python.exe scripts/wcag_contrast_audit.py
```

This utility:
- Calculates contrast ratios for predefined theme color combinations
- Applies WCAG 2.1 AA thresholds (4.5:1 for normal text, 3:1 for large text and non-text UI components)
- Reports pass/fail status for 18 predefined color pairs
- **Latest audit results:** 18 of 18 predefined color-pair checks passed
- This result does not establish full application WCAG compliance.

---

## 8. Quality Gates

Run code formatting and linting checks across all codebase directories:

```powershell
ruff check app tests
ruff format --check app tests
black --check app tests
```

All quality gates must exit with code 0.

---

## 9. Project Structure

```
Phase-II_Development/
├── app/
│   ├── main.py                     # Entry point & navigation registry
│   ├── pages/                      # Streamlit UI page modules (00 to 05)
│   ├── services/                   # Pure business logic (data loader, profiler, cleaner, eda, statistics)
│   ├── database/                   # SQLite lifecycle, authorizer, and query catalogue
│   ├── models/                     # Typed data schemas and validation models
│   ├── components/                 # Reusable UI widgets and KPI cards
│   ├── utils/                      # Plotly charts factory, formatting, styling, logging
│   └── assets/                     # Static application assets
├── scripts/
│   ├── generate_demo_data.py       # Deterministic synthetic data generator
│   └── wcag_contrast_audit.py      # WCAG 2.1 contrast ratio calculator
├── tests/
│   ├── unit/                       # Unit tests for services, models, and presentation
│   └── integration/                # End-to-end integration and cross-layer workflow tests
├── docs/                           # Architecture, SDLC requirements, design, and implementation specs
├── pyproject.toml                  # Ruff and Black tool configuration
├── requirements.txt                # Pinned runtime dependencies
├── requirements-dev.txt            # Pinned testing and linting tools
└── CHANGELOG.md                    # Keep a Changelog version history
```

---

## 10. Privacy & Dataset Separation

The authentic internship dataset is strictly protected:
- The path `data/raw/internship_dataset.xlsx` is reserved exclusively for the authentic local dataset.
- Synthetic generation outputs are confined to `data/raw/synthetic_demo_dataset.xlsx`.
- Only `.xlsx` and `.csv` files are ignored by the corresponding Git ignore patterns to prevent sensitive or authentic records from entering version control.
- `scripts/generate_demo_data.py` employs a fail-closed guard preventing accidental overwrites of the authentic dataset.

---

## 11. Theme & Accessibility

The application implements a warm TMU-inspired color palette for visual comfort and accessibility:

- **Background:** Warm ivory (#F8F1E5) and cream white (#FFF9EF)
- **Headings:** Deep navy (#17324D) for excellent contrast
- **Primary actions:** Warm orange (#F28C00) with dark navy text
- **Borders:** Darker beige (#968568)

The contrast utility checked 18 predefined color pairs, and all 18 passed their configured contrast thresholds. This result does not establish full application WCAG compliance.