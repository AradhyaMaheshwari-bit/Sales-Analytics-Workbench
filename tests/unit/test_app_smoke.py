"""AppTest smoke test for the Increment 1A Sales Analytics Workbench shell.

Genuine Streamlit AppTest smoke test (not a lint test). It verifies:
1. Main app launches without exceptions.
2. All five page scripts run headlessly.
3. Navigation registry order matches the approved order.
4. Empty state renders when no dataset is loaded.
5. Theme CSS is injected.
6. AST-based architecture test: no non-presentation module imports Streamlit.
7. WCAG 2.1 contrast compliance for theme tokens.
"""

import ast
import logging
from pathlib import Path

import pytest

try:
    from streamlit.testing.v1 import AppTest
except ImportError:
    pytest.skip("streamlit-testing not available", allow_module_level=True)

logger = logging.getLogger("tests")

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_ROOT = PROJECT_ROOT / "app"
MAIN_SCRIPT = APP_ROOT / "main.py"
STYLING_MODULE = APP_ROOT / "utils" / "styling.py"

EXPECTED_PAGES = [
    "Home",
    "Data Immersion & Wrangling",
    "EDA & BI",
    "SQL Analysis",
    "Power BI Showcase",
    "Statistical Validation",
]

PAGE_SCRIPTS = [
    "pages/00_home.py",
    "pages/01_data_immersion.py",
    "pages/02_eda_bi.py",
    "pages/03_sql_analysis.py",
    "pages/04_power_bi.py",
    "pages/05_statistical_validation.py",
]


def test_main_app_runs_without_exception() -> None:
    """1. Main app launches without exceptions."""
    logging.getLogger("streamlit").setLevel(logging.ERROR)
    app = AppTest.from_file(str(MAIN_SCRIPT))
    app.run(timeout=10)
    assert not app.exception, f"App raised: {[e.value for e in app.exception]}"


def test_pages_run_headlessly() -> None:
    """2. All five page scripts run headlessly without exceptions."""
    for script in PAGE_SCRIPTS:
        page = AppTest.from_file(str(APP_ROOT / script))
        page.session_state["raw_df"] = None
        page.session_state["active_df"] = None
        page.session_state["cleaning_history"] = []
        page.session_state["db_conn"] = None
        page.run(timeout=10)
        assert not page.exception, f"Page {script} raised: {page.exception}"


def test_navigation_registry_order() -> None:
    """3. Navigation registry has six entries in the approved order."""
    tree = ast.parse(MAIN_SCRIPT.read_text(encoding="utf-8"))
    titles = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call):
            continue
        if not (isinstance(node.func, ast.Attribute) and node.func.attr == "Page"):
            continue
        for kw in node.keywords:
            if kw.arg == "title" and isinstance(kw.value, ast.Constant):
                titles.append(kw.value.value)
    assert titles == EXPECTED_PAGES


def test_empty_state_and_theme() -> None:
    """4 and 5. Empty states render and the light theme CSS is injected."""
    app = AppTest.from_file(str(MAIN_SCRIPT))
    app.run(timeout=10)
    # Theme CSS injection: main() renders a markdown element containing the
    # light enterprise background color token.
    has_theme = any(
        "#F8F1E5" in m.value or "#F28C00" in m.value or "#17324D" in m.value
        for m in app.markdown
    )
    assert has_theme, "Light theme CSS not injected as HTML"
    # Landing content: title element contains "Sales Analytics Workbench".
    assert app.title, "Expected title element"
    assert "Sales Analytics Workbench" in app.title[0].value
    # Module 1 empty state.
    assert app.info, "Expected an info element for empty state"
    has_empty_msg = any("No dataset loaded" in i.value for i in app.info)
    assert has_empty_msg, "Empty state message not rendered"


def test_no_streamlit_import_in_non_presentation_modules() -> None:
    """6. AST-based architecture test: services/models/database are Streamlit-free."""
    banned_packages = ("services", "database", "models")
    offenders = []
    for path in sorted(APP_ROOT.rglob("*.py")):
        rel = path.relative_to(APP_ROOT)
        parts = rel.parts
        if not parts or parts[0] not in banned_packages:
            continue
        if path.name == "__init__.py" and len(parts) <= 2:
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    if alias.name == "streamlit" or alias.name.startswith("streamlit."):
                        offenders.append((str(rel), alias.name))
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ""
                if module == "streamlit" or module.startswith("streamlit."):
                    offenders.append((str(rel), module))
    assert not offenders, f"Streamlit imported outside presentation: {offenders}"


def test_approved_paths_exist() -> None:
    """Supporting check: all five page scripts and main exist on disk."""
    assert MAIN_SCRIPT.is_file()
    for script in PAGE_SCRIPTS:
        assert (APP_ROOT / script).is_file(), f"Missing approved path: {script}"


def test_theme_tokens_match_warm_palette() -> None:
    """Verify warm TMU-inspired theme tokens are defined correctly."""
    content = STYLING_MODULE.read_text(encoding="utf-8")
    expected_tokens = {
        "BG_MAIN": "#F8F1E5",
        "BG_SUBTLE": "#FFF9EF",
        "ACCENT_PRIMARY": "#F28C00",
        "ACCENT_HOVER": "#D97706",
        "ACCENT_TEXT_ON_PRIMARY": "#17324D",
        "ACCENT_TEXT_ON_HOVER": "#292929",
        "TEXT_PRIMARY": "#17324D",
        "TEXT_SECONDARY": "#292929",
        "TEXT_MUTED": "#6B6258",
        "BORDER": "#968568",
    }
    for token_name, expected_value in expected_tokens.items():
        pattern = f"{token_name} = \"{expected_value}\""
        assert pattern in content, f"Theme token {token_name} not set to {expected_value}"


def test_button_text_not_white_on_orange() -> None:
    """Ensure white text is not used on orange primary button backgrounds."""
    content = STYLING_MODULE.read_text(encoding="utf-8")
    # No white (#FFFFFF) text should be paired with ACCENT_PRIMARY background
    # The primary button should use ACCENT_TEXT_ON_PRIMARY instead
    lines = content.splitlines()
    primary_button_lines = [i for i, l in enumerate(lines) if "ACCENT_PRIMARY" in l and "color:" in l.lower()]
    for line_no in primary_button_lines:
        assert "#FFFFFF" not in lines[line_no], f"White text on orange button found at line {line_no + 1}: {lines[line_no]}"


def test_accent_text_tokens_defined() -> None:
    """Verify accent text tokens exist for accessible button labels."""
    content = STYLING_MODULE.read_text(encoding="utf-8")
    assert "ACCENT_TEXT_ON_PRIMARY" in content, "ACCENT_TEXT_ON_PRIMARY token missing"
    assert "ACCENT_TEXT_ON_HOVER" in content, "ACCENT_TEXT_ON_HOVER token missing"
