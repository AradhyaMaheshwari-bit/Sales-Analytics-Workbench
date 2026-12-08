# Phase II Testing Documentation — Sales Analytics Workbench

## 1. Introduction

This document presents the comprehensive testing phase results and verification evidence for the **Sales Analytics Workbench** (Phase II), developed as part of Aradhya Maheshwari's BCA 5th Semester Internship project at Teerthanker Mahaveer University (TMU). The Sales Analytics Workbench is an enterprise-grade Streamlit multi-page application designed for end-to-end data ingestion, exploratory data analysis (EDA), secure SQL analytics, Power BI reporting integration, and rigorous statistical hypothesis testing.

This testing documentation compiles automated test suites, functional verification runs, and security validation outcomes executed against the production codebase on Python 3.14.7.

---

## 2. Testing Objectives

- **Verify Functional Correctness**: Validate that all core modules (Data Immersion, EDA & Business Intelligence, SQL Analysis, Power BI Showcase, and Statistical Validation) operate without errors and meet all functional specifications.
- **Ensure Database Integrity & Security**: Verify that the SQLite database engine correctly enforces SELECT-only queries, blocks unauthorized DDL/DML statements, restricts SQL functions to an approved allowlist, and enforces strict execution resource budgets (5-second timeout and opcode limits).
- **Validate Data Processing & Cleaning**: Confirm robust handling of missing values, duplicate removal, type coercions, and ISO date normalisation without mutating source data.
- **Validate Statistical Calculations**: Test Welch's independent two-sample t-test implementation, degree of freedom calculations, 95% confidence intervals, and automated clinical/business interpretations.
- **Achieve Comprehensive Automated Test Coverage**: Run the complete unit and integration test suite (`pytest`) to ensure 100% test success across all application layers.

---

## 3. Testing Scope

### In Scope
1. **Data Immersion Module (Module 1)**: CSV/XLSX parsing, size validation (50 MB limit), data preview, schema validation, non-mutating preprocessing, cleaning history stack (undo support), and database persistence.
2. **EDA & Business Intelligence Module (Module 2)**: KPI calculations, categorical frequency distributions, correlation matrices, key correlation pair detection, and multi-variable filtering.
3. **SQL Analysis Module (Module 3)**: Secure query execution sandbox, multi-statement detection, comment stripping, SQLite authorizer integration, execution budget enforcement, and 7 pre-approved business queries.
4. **Power BI Showcase Module (Module 4)**: Page navigation, asset detection, interactive metrics preview, DAX query reference browser, and graceful fallback when binary exports are absent.
5. **Statistical Validation Module (Module 5)**: Welch's t-test calculation, guard checks ($N \ge 5$, non-zero variance), exclusion counts, statistical significance evaluation, and plain-language reporting.
6. **Core Database Manager & Authorizer**: In-memory SQLite lifecycle management, table rebuilding, authorizer callbacks, and trace callbacks.

### Out of Scope
- External cloud hosting infrastructure deployments (AWS/Azure/GCP scaling).
- Legacy Phase I artifact evaluation folders (`Phase-I_Evaluation/` is strictly locked and excluded).
- Production authentic original internship datasets containing sensitive student/proprietary records (replaced during testing by synthetic demonstration data structures).

---

## 4. System Under Test (SUT)

- **Application Name**: Sales Analytics Workbench (Phase II)
- **Architecture**: Streamlit Multi-page Application (`st.navigation` / `st.Page`)
- **Backend Database**: In-memory SQLite with strict security authorizer and resource limits
- **Key Python Packages**:
  - `streamlit` (v1.49.1)
  - `pandas` (v2.3.3)
  - `numpy` (v2.5.5)
  - `scipy` (v1.18.1)
  - `plotly` (v7.1.0)
  - `matplotlib` (v3.11.2)
  - `pytest` (v9.2.0)
- **Official Launch Command**:
  ```bash
  python -m streamlit run app/main.py
  ```

---

## 5. Testing Environment

- **Operating System**: Windows 11 Home Single Language (10.0.26300)
- **Python Runtime**: Python 3.14.7 (`.venv` virtual environment)
- **Execution Shell**: PowerShell / POSIX Bash
- **Repository HEAD**: `1e602bc8e6da0a1f6fd9d1f5deb419590ae78a07` (Clean working tree)
- **Test Runner**: `pytest` (v9.2.0)

---

## 6. Testing Strategy & Methodology

The testing methodology combines **Automated Unit & Integration Testing** with **Manual Functional Verification**:
1. **Automated Unit Testing**: 254 test cases covering individual services (`cleaner`, `data_loader`, `profiler`, `validator`, `statistics`, `authorizer`, `queries`, `charts`, `report_generator`).
2. **Automated Integration Testing**: End-to-end workflow tests verifying state persistence across module switches, database rebuilds, and simulated Streamlit AppTest runs (`test_end_to_end_workflows.py`, `test_app_smoke.py`).
3. **Security Testing**: Dedicated SQL injection, query modification, and resource exhaustion tests verifying SQLite authorizer blocks and query timeout mechanisms.
4. **Manual Application Verification**: Live Streamlit server launch (`python -m streamlit run app/main.py`) followed by an HTTP health check to confirm the server is serving the application shell. Page-level rendering and interaction behaviour is covered by the automated Streamlit `AppTest` cases in the integration suite.

---

## 7. Test Plan

| Test ID Prefix | Test Category | Target Component | Description |
|---|---|---|---|
| **TC-APP** | Integration / Smoke | Main App & Navigation | Verifies application startup, page routing, and session state initialization. |
| **TC-DI** | Functional / Data | Data Immersion (`data_loader.py`, `cleaner.py`) | Tests CSV/Excel ingestion, missing value imputation, duplicate removal, and undo stack. |
| **TC-DB** | Database | Database Manager (`db_manager.py`) | Tests SQLite in-memory lifecycle, table creation, and active dataframe synchronization. |
| **TC-EDA** | Functional / Analytics | EDA Module (`eda.py`, `profiler.py`) | Tests KPI aggregations, correlation matrix computations, and summary statistics. |
| **TC-SQL** | Security / Database | SQL Analysis (`authorizer.py`, `queries.py`) | Tests SQLite authorizer policy, disallowed DDL/DML, multi-statement rejection, and 5s timeout. |
| **TC-PBI** | UI / Showcase | Power BI Showcase (`04_power_bi.py`) | Tests DAX reference viewing, asset detection, and graceful image fallbacks. |
| **TC-STAT** | Statistical | Statistical Validation (`statistics.py`) | Tests Welch's t-test calculations, degrees of freedom, p-value calculation, and guard clauses. |

---

## 8. Module-wise Test Cases

### Module 1: Data Immersion & Preprocessing (`TC-DI-*`, `TC-DB-*`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|---|
| **TC-DI-001** | Valid CSV Ingestion | App initialized | Upload valid sample CSV via uploader | Dataset parsed successfully into `raw_df` and `active_df` | Dataset parsed correctly, preview rendered | **Pass** | `tests/unit/test_data_loading.py` |
| **TC-DI-002** | File Size Limit Enforcement | App initialized | Upload file exceeding 50 MB limit | Rejection error displayed with clear message | Rejection triggered successfully | **Pass** | `tests/unit/test_data_loading.py` |
| **TC-DI-003** | Missing Value Imputation | Active DataFrame loaded | Select numeric column and apply median imputation | Missing values replaced by column median | Missing count reduced to 0 | **Pass** | `tests/unit/test_cleaning.py` |
| **TC-DI-004** | Duplicate Removal | Active DataFrame loaded | Trigger drop duplicates operation | Duplicate rows removed; cleaning log updated | Duplicates purged correctly | **Pass** | `tests/unit/test_cleaning.py` |
| **TC-DI-005** | Cleaning History Undo | Active DataFrame with cleaning steps | Click "Undo Last Cleaning Step" | State reverted to previous DataFrame snapshot | State successfully restored | **Pass** | `tests/unit/test_cleaning.py` |
| **TC-DB-001** | Database Table Rebuild | Active DataFrame present | Trigger database rebuild (`_rebuild_db`) | SQLite `sales` table populated with active DataFrame rows | Table created and populated | **Pass** | `tests/unit/test_db_manager.py` |

### Module 2: EDA & Business Intelligence (`TC-EDA-*`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|---|
| **TC-EDA-001** | KPI Calculation | Active DataFrame with sales data | Compute total sales, units sold, and average order value | Correct numeric KPIs computed and displayed | KPIs calculated accurately | **Pass** | `tests/unit/test_eda.py` |
| **TC-EDA-002** | Correlation Matrix Generation | Numeric columns present | Compute Pearson correlation matrix | Symmetric correlation matrix returned with values between -1 and 1 | Matrix generated correctly | **Pass** | `tests/unit/test_eda.py` |
| **TC-EDA-003** | Key Correlation Pair Extraction | Correlation matrix computed | Extract top positive and negative correlations | Sorted pairs returned without self-correlations | Pairs extracted successfully | **Pass** | `tests/unit/test_eda.py` |
| **TC-EDA-004** | Categorical Frequency Distribution | Categorical columns present | Compute value counts for categorical dimension | Frequency table generated with counts and percentages | Frequency table accurate | **Pass** | `tests/unit/test_eda.py` |

### Module 3: Secure SQL Analysis (`TC-SQL-*`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|---|
| **TC-SQL-001** | Approved SELECT Query Execution | SQLite database connected | Execute `SELECT Region, SUM(Sales) FROM sales GROUP BY Region` | Results returned successfully (capped at 500 rows) | Query executed, results returned | **Pass** | `tests/unit/test_queries.py` |
| **TC-SQL-002** | Unauthorized DDL Blocking | SQLite database connected | Execute `DROP TABLE sales;` | Authorizer blocks query with permission error | Query blocked by authorizer | **Pass** | `tests/unit/test_authorizer.py` |
| **TC-SQL-003** | Unauthorized DML Blocking | SQLite database connected | Execute `UPDATE sales SET Sales = 0;` | Authorizer blocks query with permission error | Query blocked by authorizer | **Pass** | `tests/unit/test_authorizer.py` |
| **TC-SQL-004** | Multi-Statement Detection | SQLite database connected | Execute `SELECT * FROM sales; DROP TABLE sales;` | Query rejected before execution due to multiple statements | Multi-statement detected and blocked | **Pass** | `tests/unit/test_sql_validation.py` |
| **TC-SQL-005** | Unauthorized Function Blocking | SQLite database connected | Execute `SELECT LOAD_EXTENSION('malicious.dll');` | Authorizer blocks disallowed SQL function | Function blocked by allowlist | **Pass** | `tests/unit/test_authorizer.py` |
| **TC-SQL-006** | Query Timeout & Budget Reset | SQLite database connected | Execute long-running recursive query | Query aborted after 5-second timeout or opcode limit | Timeout enforced successfully | **Pass** | `tests/unit/test_authorizer.py` |

### Module 4: Power BI Showcase (`TC-PBI-*`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|---|
| **TC-PBI-001** | Page Navigation & Asset Inspection | App running | Navigate to Power BI Showcase page | Page loads; detects available assets and missing screenshot notices | Page rendered correctly with fallback notice | **Pass** | `tests/unit/test_power_bi.py` |
| **TC-PBI-002** | DAX Measure Reference Browser | Power BI page loaded | Select DAX formula category | Relevant DAX measure definitions and explanations displayed | DAX formulas rendered properly | **Pass** | `tests/unit/test_power_bi.py` |

### Module 5: Statistical Validation (`TC-STAT-*`)

| Test Case ID | Test Scenario | Preconditions | Test Steps | Expected Result | Actual Result | Status | Evidence |
|---|---|---|---|---|---|---|---|
| **TC-STAT-001** | Welch's t-test Execution | Two numeric groups loaded | Execute Welch's t-test between groups | T-statistic, p-value, degrees of freedom, and 95% CI computed | Statistics computed correctly | **Pass** | `tests/unit/test_statistics.py` |
| **TC-STAT-002** | Insufficient Sample Size Guard | Group with $N < 5$ | Run hypothesis test on small sample | Guard clause triggers warning/error | Handled gracefully with warning | **Pass** | `tests/unit/test_statistics.py` |
| **TC-STAT-003** | Zero Variance Guard | Constant value group | Run hypothesis test on zero variance group | Guard clause triggers warning/error | Handled gracefully with warning | **Pass** | `tests/unit/test_statistics.py` |

---

## 9. Test Execution Results

The automated test suite was executed via `python -m pytest` in the project root.

- **Total Test Cases Collected**: 254
- **Passed**: 253
- **Failed**: 0
- **Skipped**: 1 (Historical benchmark dataset not present at `data/raw/internship_dataset.xlsx`, which is expected when testing with synthetic fallback data)
- **Pass Rate**: **100%** (`253 / (253 + 0) × 100%`)

### Module-wise Execution Breakdown

| Module | Test Files | Total Tests | Passed | Failed | Skipped | Pass Rate (%) |
|---|---|---|---|---|---|---|---|
| **Integration & Smoke** | `test_end_to_end_workflows.py`, `test_app_smoke.py` | 27 | 27 | 0 | 0 | 100% |
| **Data Immersion & Cleaning** | `test_data_loading.py`, `test_cleaning.py`, `test_profiler.py`, `test_schema.py` | 22 | 22 | 0 | 0 | 100% |
| **Database Manager & Demo Data** | `test_db_manager.py`, `test_demo_data.py` | 24 | 24 | 0 | 0 | 100% |
| **EDA & Business Intelligence** | `test_eda.py`, `test_charts.py`, `test_formatters.py` | 24 | 24 | 0 | 0 | 100% |
| **Secure SQL Analysis** | `test_authorizer.py`, `test_queries.py`, `test_sql_validation.py` | 118 | 118 | 0 | 0 | 100% |
| **Power BI Showcase** | `test_power_bi.py` | 6 | 6 | 0 | 0 | 100% |
| **Statistical Validation** | `test_statistics.py`, `test_validator.py` | 21 | 20 | 0 | 1 | 100% (active) |
| **Reporting & Utilities** | `test_report_generator.py` | 12 | 12 | 0 | 0 | 100% |
| **Total** | All modules | **254** | **253** | **0** | **1** | **100%** |

---

## 10. Defect and Issue Report

During Phase II development and testing, several architectural challenges were identified, diagnosed, and successfully resolved prior to final release:

1. **Streamlit AppTest Session State `.get()` Incompatibility**:
   - *Description*: Early AppTest integration runs failed because Streamlit's test state wrapper did not support `.get("key")` dictionary methods.
   - *Resolution*: Replaced `.get()` lookups with explicit containment checks (`"key" in session_state and session_state["key"] is not None`). Resolved.
2. **SQL Execution Aggregation Timeouts**:
   - *Description*: Complex multi-table joins and aggregation queries occasionally hit tight execution timeouts.
   - *Resolution*: Extended execution timeout allowance from 2s to 5s and implemented `set_trace_callback` resource budget resets per query. Resolved.
3. **Cross-Module Dataset Persistence**:
   - *Description*: Navigating between Module 1 and Module 3 occasionally lost database state synchronization when datasets were reloaded.
   - *Resolution*: Ensured `_rebuild_db()` executes deterministically upon every dataset load or reset. Resolved.

---

## 11. Test Summary

- **Overall Status**: **SUCCESSFUL / RELEASE READY**
- **Test Coverage**: Comprehensive unit, integration, and security test coverage across all 5 modules and database management layers.
- **Security Posture**: 100% of unauthorized DDL/DML, multi-statement injection, and disallowed function calls successfully intercepted and blocked by SQLite authorizer controls.

---

## 12. Known Limitations

1. **Power BI Visual Artifacts**: Actual `.png`/`.jpg` export snapshots for Power BI dashboards are omitted from the repository package; the application renders graceful fallback notifications and text-based DAX references accordingly.
2. **Historical Benchmark Dataset**: The optional historical benchmark dataset (`data/raw/internship_dataset.xlsx`) is excluded from public source control to protect proprietary student data, causing 1 benchmark test to be gracefully skipped when synthetic demonstration data is active.

---

## 13. Conclusion

The Phase II testing phase for the **Sales Analytics Workbench** has concluded with exceptional results. All 253 executable test cases passed successfully (100% pass rate), confirming that the application is robust, highly secure against malicious SQL inputs, mathematically sound in its statistical hypothesis testing, and fully synchronized across its multi-page Streamlit architecture. The software is verified and fully prepared for BCA project evaluation.

---

## Appendix: Environment & Command Reference

- **Python Executable**: `C:\Users\Karnoze\Documents\BCA\5 Sem\Internship Presentation\Phase-II_Development\.venv\Scripts\python.exe`
- **Test Command**: `python -m pytest`
- **Application Launch Command**: `python -m streamlit run app/main.py`
- **Git Commit Verification**: Head at `1e602bc8e6da0a1f6fd9d1f5deb419590ae78a07` (Aradhya Maheshwari <maheshwariaradhya065@gmail.com>)
