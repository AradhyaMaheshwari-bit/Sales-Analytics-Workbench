"""Warm enterprise theme for the Sales Analytics Workbench.

Single source of styling tokens used by the application shell, components,
charts, and pages. Implements the warm ivory, cream white, warm orange,
and deep navy palette inspired by TMU university portal design standards.
"""

BG_MAIN = "#F8F1E5"          # Warm ivory
BG_SUBTLE = "#FFF9EF"        # Cream white
ACCENT_PRIMARY = "#F28C00"     # Warm orange
ACCENT_HOVER = "#D97706"       # Deep amber
ACCENT_TEXT_ON_PRIMARY = "#17324D"  # Deep navy (for text on orange)
ACCENT_TEXT_ON_HOVER = "#292929"    # Dark charcoal (for text on amber hover)
TEXT_PRIMARY = "#17324D"       # Deep navy
TEXT_SECONDARY = "#292929"     # Dark charcoal
TEXT_MUTED = "#6B6258"         # Warm grey
BORDER = "#968568"             # Darker beige for 3:1 contrast with ivory
CARD_BG = "#FFF9EF"          # Cream white
CARD_BORDER = "#E7D9C5"      # Warm beige
CARD_SHADOW = "0 1px 3px 0 rgb(23 50 77 / 0.08)"
SUCCESS = "#10B981"
WARNING = "#D97706"
ERROR = "#EF4444"
INFO = "#2563EB"

THEME_CSS = f"""
<style>
    /* ------------------------------------------------------------------ */
    /* App shell                                                          */
    /* ------------------------------------------------------------------ */
    .stApp {{
        background-color: {BG_MAIN};
        color: {TEXT_SECONDARY};
    }}

    .block-container {{
        padding-top: 1.5rem;
        padding-bottom: 2rem;
        max-width: 100%;
        background-color: {BG_MAIN};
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

    .stSidebar h1, .stSidebar h2, .stSidebar h3, .stSidebar p, .stSidebar span, .stSidebar label {{
        color: {TEXT_PRIMARY};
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
        border-color: {ACCENT_PRIMARY};
        color: {ACCENT_PRIMARY};
        background-color: {BG_MAIN};
    }}

    .stSidebar .stButton > button[kind="primary"] {{
        background-color: {ACCENT_PRIMARY};
        color: {ACCENT_TEXT_ON_PRIMARY};
        border-color: {ACCENT_PRIMARY};
    }}

    .stSidebar .stButton > button[kind="primary"]:hover {{
        background-color: {ACCENT_HOVER};
        color: {ACCENT_TEXT_ON_HOVER};
        border-color: {ACCENT_HOVER};
    }}

    /* ------------------------------------------------------------------ */
    /* Buttons                                                            */
    /* ------------------------------------------------------------------ */
    .stButton > button,
    .stDownloadButton > button {{
        background-color: {ACCENT_PRIMARY};
        color: {ACCENT_TEXT_ON_PRIMARY};
        border: 1px solid {ACCENT_PRIMARY};
        border-radius: 0.5rem;
        font-weight: 500;
        transition: background-color 0.15s ease, border-color 0.15s ease;
    }}

    .stButton > button:hover {{
        background-color: {ACCENT_HOVER};
        color: {ACCENT_TEXT_ON_HOVER};
        border-color: {ACCENT_HOVER};
    }}

    .stButton > button[kind="secondary"],
    .stButton > button.secondary {{
        background-color: {BG_SUBTLE};
        color: {TEXT_PRIMARY};
        border: 1px solid {BORDER};
    }}

    .stButton > button[kind="secondary"]:hover,
    .stButton > button.secondary:hover {{
        background-color: {BG_MAIN};
        border-color: {ACCENT_PRIMARY};
        color: {ACCENT_TEXT_ON_PRIMARY};
    }}

    .stButton > button[kind="tertiary"] {{
        background-color: transparent;
        color: {TEXT_MUTED};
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
        color: {TEXT_MUTED};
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
        color: {TEXT_MUTED};
        text-transform: uppercase;
        letter-spacing: 0.03em;
    }}

    [data-testid="stMetricDelta"] {{
        font-size: 0.875rem;
        font-weight: 500;
    }}

    /* ------------------------------------------------------------------ */
    /* Containers / Cards (Streamlit native container border=True)         */
    /* ------------------------------------------------------------------ */
    [data-testid="stVerticalBlock"] [data-testid="stContainer"] {{
        background-color: {CARD_BG};
        border: 1px solid {BORDER};
        border-radius: 0.75rem;
        padding: 0.5rem;
    }}

    /* ------------------------------------------------------------------ */
    /* Dataframes and tables                                              */
    /* ------------------------------------------------------------------ */
    .stDataFrame {{
        border: 1px solid {BORDER};
        border-radius: 0.5rem;
        overflow: hidden;
        background-color: {CARD_BG};
    }}

    /* ------------------------------------------------------------------ */
    /* Expanders                                                          */
    /* ------------------------------------------------------------------ */
    .stExpander {{
        border: 1px solid {BORDER};
        border-radius: 0.5rem;
        margin-bottom: 0.75rem;
        background-color: {CARD_BG};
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
        border: 1px solid {BORDER};
        background-color: {CARD_BG};
    }}

    .stAlert > div {{
        padding: 0.75rem 1rem;
        color: {TEXT_PRIMARY};
    }}

    /* ------------------------------------------------------------------ */
    /* Tabs                                                               */
    /* ------------------------------------------------------------------ */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 0.5rem;
        background-color: transparent;
    }}

    .stTabs [data-baseweb="tab"] {{
        background-color: {BG_SUBTLE};
        border: 1px solid {BORDER};
        border-radius: 0.5rem;
        color: {TEXT_MUTED};
        font-weight: 500;
        padding: 0.5rem 1rem;
    }}

    .stTabs [aria-selected="true"] {{
        background-color: {ACCENT_PRIMARY};
        color: {ACCENT_TEXT_ON_PRIMARY};
        border-color: {ACCENT_PRIMARY};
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
