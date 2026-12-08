"""Application entry point for the Sales Analytics Workbench.

Initializes Streamlit page configuration, the light enterprise theme, shared
``st.session_state`` state, and the six-page navigation shell.
"""

import streamlit as st

from app.utils.logger import logger
from app.utils.styling import THEME_CSS

PAGES = [
    st.Page(
        "pages/00_home.py",
        title="Home",
        icon=":material/home:",
        default=True,
    ),
    st.Page(
        "pages/01_data_immersion.py",
        title="Data Immersion & Wrangling",
        icon=":material/data_exploration:",
    ),
    st.Page(
        "pages/02_eda_bi.py",
        title="EDA & BI",
        icon=":material/bar_chart:",
    ),
    st.Page(
        "pages/03_sql_analysis.py",
        title="SQL Analysis",
        icon=":material/code:",
    ),
    st.Page(
        "pages/04_power_bi.py",
        title="Power BI Showcase",
        icon=":material/dashboard:",
    ),
    st.Page(
        "pages/05_statistical_validation.py",
        title="Statistical Validation",
        icon=":material/query_stats:",
    ),
]


def _initialize_session_state() -> None:
    """Seed shared session state once per session."""
    defaults = {
        "raw_df": None,
        "active_df": None,
        "cleaning_history": [],
        "db_conn": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _inject_theme() -> None:
    """Inject the light enterprise CSS theme."""
    st.markdown(THEME_CSS, unsafe_allow_html=True)


def _render_sidebar_identity() -> None:
    """Render the sidebar identity block and workspace status."""
    st.sidebar.title("Sales Analytics")
    st.sidebar.caption("Sales analytics workspace")
    st.sidebar.divider()

    active_df = st.session_state.get("active_df")
    if active_df is not None and not active_df.empty:
        st.sidebar.success(f"Dataset active: {len(active_df):,} rows")
    else:
        st.sidebar.info("No dataset loaded")
    st.sidebar.divider()


def main() -> None:
    """Boot the application."""
    st.set_page_config(
        page_title="Sales Analytics Workbench",
        page_icon=":material/analytics:",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    _initialize_session_state()
    _inject_theme()
    _render_sidebar_identity()

    pg = st.navigation(PAGES)
    pg.run()

    logger.info("Application launched — Sales Analytics Workbench")


if __name__ == "__main__":
    main()
