"""Light enterprise theme for the Sales Analytics Workbench.

Single source of styling tokens used by the application shell, components,
charts, and pages. Replaces the previous dark navy theme with a clean,
professional light theme suitable for a standalone analytics product.
"""

BG_MAIN = "#FFFFFF"
BG_SUBTLE = "#F8FAFC"
ACCENT_BLUE = "#2563EB"
ACCENT_BLUE_HOVER = "#1D4ED8"
TEXT_PRIMARY = "#111827"
TEXT_SECONDARY = "#6B7280"
TEXT_MUTED = "#9CA3AF"
BORDER = "#E5E7EB"
CARD_BG = "#FFFFFF"
CARD_BORDER = "#E5E7EB"
CARD_SHADOW = "0 1px 2px 0 rgb(0 0 0 / 0.05)"
SUCCESS = "#10B981"
WARNING = "#F59E0B"
ERROR = "#EF4444"
INFO = "#3B82F6"

THEME_CSS = f"""
<style>
    /* ------------------------------------------------------------------ */
    /* App shell                                                          */
    /* ------------------------------------------------------------------ */
    .stApp {{
        background-color: {BG_MAIN};
        color: {TEXT_PRIMARY};
    }}

    .block-container {{
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 100%;
    }}

    /* ------------------------------------------------------------------ */
    /* Typography                                                         */
    /* ------------------------------------------------------------------ */
    h1, h2, h3, h4, h5, h6 {{
        color: {TEXT_PRIMARY};
        font-weight: 600;
        letter-spacing: -0.01em;
    }}

    h1 {{
        font-size: 1.75rem;
        margin-bottom: 0.5rem;
    }}

    h2 {{
        font-size: 1.25rem;
        margin-top: 1.5rem;
        margin-bottom: 0.75rem;
    }}

    h3 {{
        font-size: 1rem;
        margin-top: 1.25rem;
        margin-bottom: 0.5rem;
    }}

    p, li, .stMarkdown, .stCaption {{
        color: {TEXT_SECONDARY};
    }}

    /* ------------------------------------------------------------------ */
    /* Sidebar                                                            */
    /* ------------------------------------------------------------------ */
    section[data-testid="stSidebar"] {{
        background-color: {BG_SUBTLE};
        border-right: 1px solid {BORDER};
    }}

    .stSidebar .stButton > button,
    .stSidebar .stDownloadButton > button {{
        width: 100%;
        justify-content: flex-start;
        text-align: left;
        background-color: transparent;
        color: {TEXT_PRIMARY};
        border: 1px solid {BORDER};
        border-radius: 0.5rem;
        padding: 0.5rem 0.75rem;
    }}

    .stSidebar .stButton > button:hover {{
        border-color: {ACCENT_BLUE};
        color: {ACCENT_BLUE};
    }}

    .stSidebar .stButton > button[kind="primary"] {{
        background-color: {ACCENT_BLUE};
        color: {BG_MAIN};
        border-color: {ACCENT_BLUE};
    }}

    .stSidebar .stButton > button[kind="primary"]:hover {{
        background-color: {ACCENT_BLUE_HOVER};
        border-color: {ACCENT_BLUE_HOVER};
    }}

    /* ------------------------------------------------------------------ */
    /* Buttons                                                            */
    /* ------------------------------------------------------------------ */
    .stButton > button,
    .stDownloadButton > button {{
        background-color: {ACCENT_BLUE};
        color: {BG_MAIN};
        border: 1px solid {ACCENT_BLUE};
        border-radius: 0.5rem;
        font-weight: 500;
        transition: background-color 0.15s ease, border-color 0.15s ease;
    }}

    .stButton > button:hover {{
        background-color: {ACCENT_BLUE_HOVER};
        border-color: {ACCENT_BLUE_HOVER};
    }}

    .stButton > button[kind="secondary"],
    .stButton > button.secondary {{
        background-color: transparent;
        color: {TEXT_PRIMARY};
        border: 1px solid {BORDER};
    }}

    .stButton > button[kind="secondary"]:hover,
    .stButton > button.secondary:hover {{
        background-color: {BG_SUBTLE};
        border-color: {ACCENT_BLUE};
    }}

    .stButton > button[kind="tertiary"] {{
        background-color: transparent;
        color: {TEXT_SECONDARY};
        border: 1px solid transparent;
    }}

    /* ------------------------------------------------------------------ */
    /* Cards                                                              */
    /* ------------------------------------------------------------------ */
    .card {{
        background-color: {CARD_BG};
        border: 1px solid {CARD_BORDER};
        border-radius: 0.75rem;
        padding: 1.25rem;
        box-shadow: {CARD_SHADOW};
        margin-bottom: 1rem;
        display: flex;
        flex-direction: column;
        gap: 0.5rem;
    }}

    .card-title {{
        font-size: 0.875rem;
        font-weight: 600;
        color: {TEXT_SECONDARY};
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin: 0;
    }}

    .card-value {{
        font-size: 1.5rem;
        font-weight: 700;
        color: {TEXT_PRIMARY};
        margin: 0;
    }}

    .card-kpi {{
        background-color: {CARD_BG};
        border: 1px solid {CARD_BORDER};
        border-radius: 0.75rem;
        padding: 1rem;
        box-shadow: {CARD_SHADOW};
        height: 100%;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
    }}

    /* ------------------------------------------------------------------ */
    /* Metrics                                                            */
    /* ------------------------------------------------------------------ */
    [data-testid="stMetricValue"] {{
        font-size: 1.5rem;
        font-weight: 700;
        color: {TEXT_PRIMARY};
    }}

    [data-testid="stMetricLabel"] {{
        font-size: 0.875rem;
        font-weight: 600;
        color: {TEXT_SECONDARY};
        text-transform: uppercase;
        letter-spacing: 0.03em;
    }}

    [data-testid="stMetricDelta"] {{
        font-size: 0.875rem;
        font-weight: 500;
    }}

    /* ------------------------------------------------------------------ */
    /* Dataframes and tables                                              */
    /* ------------------------------------------------------------------ */
    .stDataFrame {{
        border: 1px solid {BORDER};
        border-radius: 0.5rem;
        overflow: hidden;
    }}

    /* ------------------------------------------------------------------ */
    /* Expanders                                                          */
    /* ------------------------------------------------------------------ */
    .stExpander {{
        border: 1px solid {BORDER};
        border-radius: 0.5rem;
        margin-bottom: 0.75rem;
    }}

    .stExpander > details > summary {{
        background-color: {BG_SUBTLE};
        color: {TEXT_PRIMARY};
        font-weight: 600;
        border-radius: 0.5rem;
    }}

    /* ------------------------------------------------------------------ */
    /* Status indicators / callouts                                       */
    /* ------------------------------------------------------------------ */
    .stAlert {{
        border-radius: 0.5rem;
        border: 1px solid transparent;
    }}

    .stAlert > div {{
        padding: 0.75rem 1rem;
    }}

    /* ------------------------------------------------------------------ */
    /* Tabs                                                               */
    /* ------------------------------------------------------------------ */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 0.5rem;
    }}

    .stTabs [data-baseweb="tab"] {{
        background-color: transparent;
        border: 1px solid {BORDER};
        border-radius: 0.5rem;
        color: {TEXT_SECONDARY};
        font-weight: 500;
        padding: 0.5rem 1rem;
    }}

    .stTabs [aria-selected="true"] {{
        background-color: {ACCENT_BLUE};
        color: {BG_MAIN};
        border-color: {ACCENT_BLUE};
    }}

    /* ------------------------------------------------------------------ */
    /* Spacing helpers                                                    */
    /* ------------------------------------------------------------------ */
    .mt-2 {{
        margin-top: 0.5rem;
    }}

    .mb-2 {{
        margin-bottom: 0.5rem;
    }}
</style>
"""