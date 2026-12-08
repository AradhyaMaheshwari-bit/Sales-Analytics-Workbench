"""Home page for the Sales Analytics Workbench.

Provides a professional workspace landing page introducing the workbench,
displaying workspace dataset status, providing KPI snapshots when data is active,
and giving clean entry cards to all analytical modules.
"""

from __future__ import annotations

import pandas as pd
import streamlit as st


def render_page() -> None:
    """Render the Home page workspace overview."""
    st.title("Sales Analytics Workbench")
    st.caption("Professional Data Ingestion, Exploration, SQL Analytics & Statistical Validation Workspace")
    st.divider()

    # Workspace Status & Metadata Card
    active_df: pd.DataFrame | None = st.session_state.get("active_df")
    load_info = st.session_state.get("load_info", {})

    status_col1, status_col2, status_col3, status_col4 = st.columns(4)
    with status_col1:
        has_data = active_df is not None and not active_df.empty
        st.metric(
            label="Dataset Status",
            value="Active" if has_data else "No Dataset Loaded",
        )
    with status_col2:
        row_count = len(active_df) if has_data else 0
        st.metric(label="Total Rows", value=f"{row_count:,}")
    with status_col3:
        col_count = len(active_df.columns) if has_data else 0
        st.metric(label="Total Columns", value=f"{col_count}")
    with status_col4:
        source_name = load_info.get("file_name", "None") if has_data else "—"
        st.metric(label="Source File", value=source_name)

    st.divider()

    # Quick Actions / Dataset Loading Call-to-Action if no data loaded
    if not has_data:
        st.info(
            "💡 **Getting Started:** No dataset is currently loaded. Navigate to "
            "**Data Immersion & Wrangling** in the sidebar to upload a CSV/Excel file "
            "or load the synthetic demo dataset."
        )
    else:
        # KPI Snapshot if data is active and has required columns
        if "Total_Sales" in active_df.columns:
            st.subheader("Workspace KPI Snapshot")
            total_rev = active_df["Total_Sales"].sum()
            total_orders = (
                len(active_df["Order_ID"].unique())
                if "Order_ID" in active_df.columns
                else len(active_df)
            )
            avg_order_val = total_rev / total_orders if total_orders > 0 else 0.0
            total_qty = (
                active_df["Quantity"].sum()
                if "Quantity" in active_df.columns
                else 0
            )

            from app.utils.formatters import format_inr, format_number

            kpi_c1, kpi_c2, kpi_c3, kpi_c4 = st.columns(4)
            with kpi_c1:
                st.metric("Total Revenue", format_inr(total_rev))
            with kpi_c2:
                st.metric("Total Orders", format_number(total_orders))
            with kpi_c3:
                st.metric("Avg Order Value", format_inr(avg_order_val))
            with kpi_c4:
                st.metric("Total Quantity", format_number(total_qty))

            st.divider()

    # Module Navigation Cards
    st.subheader("Analytical Workspaces")
    st.markdown(
        "Select an analytical module from the sidebar or use the overview cards below:"
    )

    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.markdown(
            """
            #### 📂 1. Data Immersion & Wrangling
            - Ingest CSV and Excel datasets up to 50 MB.
            - Comprehensive schema validation and auto-mapping.
            - Automated data profiling (missing values, duplicates, anomalies).
            - Configurable cleaning pipeline with history tracking and undo.
            - Business rule validation and multi-format export.
            """
        )
        st.markdown(
            """
            #### 📊 2. EDA & Business Intelligence
            - Executive KPI summaries and financial aggregates.
            - Interactive Plotly charts (Revenue by Category, Monthly Trend, City).
            - Correlation matrices and key correlation pair detection.
            - Descriptive statistics and categorical frequency distributions.
            - Multi-variable interactive filtering.
            """
        )
        st.markdown(
            """
            #### 🔍 3. SQL Analysis
            - Pre-approved business query catalog with parameterized execution.
            - Secure custom SELECT query sandbox against in-memory SQLite.
            - Engine-level security authorizer restricting DDL/DML and functions.
            - Execution resource budgets (5-second timeout, 500-row result caps).
            """
        )
    with col_m2:
        st.markdown(
            """
            #### 📈 4. Power BI Showcase
            - Interactive dashboard deliverable viewer and screenshot inspection.
            - Filtered dashboard state exploration.
            - Comprehensive DAX measure reference cards (Calculated measures).
            - Slicers and dynamic visualization capability documentation.
            """
        )
        st.markdown(
            """
            #### 📐 5. Statistical Validation
            - Rigorous hypothesis testing ($H_0$ vs $H_1$).
            - Welch's independent two-sample t-test (unequal variances).
            - Exact p-values, t-statistics, degrees of freedom, and 95% CIs.
            - Automated statistical interpretation and cohort distribution overlay.
            """
        )


def main() -> None:
    """Entry point for the Home page."""
    render_page()


if __name__ == "__main__":
    main()
