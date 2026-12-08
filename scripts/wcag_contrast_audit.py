#!/usr/bin/env python3
"""WCAG 2.1 contrast ratio calculator for theme color audit."""

from __future__ import annotations


def hex_to_rgb(hex_color: str) -> tuple[int, int, int]:
    """Convert hex color to RGB tuple."""
    hex_color = hex_color.lstrip("#")
    return tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))


def relative_luminance(r: int, g: int, b: int) -> float:
    """Calculate relative luminance per WCAG 2.1."""
    def channel_luminance(c: int) -> float:
        c_srgb = c / 255
        if c_srgb <= 0.03928:
            return c_srgb / 12.92
        return ((c_srgb + 0.055) / 1.055) ** 2.4

    return 0.2126 * channel_luminance(r) + 0.7152 * channel_luminance(g) + 0.0722 * channel_luminance(b)


def contrast_ratio(color1: str, color2: str) -> float:
    """Calculate WCAG contrast ratio between two hex colors."""
    r1, g1, b1 = hex_to_rgb(color1)
    r2, g2, b2 = hex_to_rgb(color2)

    l1 = relative_luminance(r1, g1, b1)
    l2 = relative_luminance(r2, g2, b2)

    lighter = max(l1, l2)
    darker = min(l1, l2)

    return (lighter + 0.05) / (darker + 0.05)


def wcag_rating(ratio: float, is_large_text: bool = False) -> str:
    """Return WCAG AA rating for contrast ratio."""
    if is_large_text:
        # Large text: 3:1 minimum for AA
        if ratio >= 3.0:
            return "AA PASS"
        else:
            return "AA FAIL"
    else:
        # Normal text: 4.5:1 minimum for AA
        if ratio >= 4.5:
            return "AA PASS"
        else:
            return "AA FAIL"


def main():
    """Audit all theme color pairs."""
    # Current theme tokens (after fixes)
    colors = {
        "BG_MAIN": "#F8F1E5",      # Warm ivory
        "BG_SUBTLE": "#FFF9EF",    # Cream white
        "ACCENT_PRIMARY": "#F28C00",  # Warm orange
        "ACCENT_HOVER": "#D97706",    # Deep amber
        "ACCENT_TEXT_ON_PRIMARY": "#17324D",  # Deep navy
        "ACCENT_TEXT_ON_HOVER": "#292929",    # Dark charcoal
        "TEXT_PRIMARY": "#17324D",    # Deep navy
        "TEXT_SECONDARY": "#292929",  # Dark charcoal
        "TEXT_MUTED": "#6B6258",      # Warm grey
        "BORDER": "#968568",          # Darker beige for contrast
        "WHITE": "#FFFFFF",
    }

    # Critical color pairs to test
    pairs = [
        # Primary buttons (with new dark text on orange)
        ("ACCENT_TEXT_ON_PRIMARY", "ACCENT_PRIMARY", "Primary button text (navy on orange)", False),
        ("ACCENT_TEXT_ON_HOVER", "ACCENT_HOVER", "Hover button text (charcoal on amber)", False),

        # Sidebar primary button (orange bg, navy text)
        ("ACCENT_TEXT_ON_PRIMARY", "ACCENT_PRIMARY", "Sidebar primary button (navy on orange)", False),

        # Active tabs
        ("ACCENT_TEXT_ON_PRIMARY", "ACCENT_PRIMARY", "Active tab text (navy on orange)", False),

        # Text on backgrounds
        ("TEXT_PRIMARY", "BG_MAIN", "Headings on ivory", False),
        ("TEXT_PRIMARY", "BG_SUBTLE", "Headings on cream", False),
        ("TEXT_SECONDARY", "BG_MAIN", "Body text on ivory", False),
        ("TEXT_SECONDARY", "BG_SUBTLE", "Body text on cream", False),
        ("TEXT_MUTED", "BG_MAIN", "Muted text on ivory", False),
        ("TEXT_MUTED", "BG_SUBTLE", "Muted text on cream", False),

        # Secondary buttons
        ("TEXT_PRIMARY", "BG_SUBTLE", "Secondary button text", False),
        ("ACCENT_TEXT_ON_PRIMARY", "BG_MAIN", "Hover secondary button text (navy on ivory)", False),

        # Borders (3:1 for UI boundaries)
        ("BORDER", "BG_MAIN", "Border visibility (non-text)", True),
        ("BORDER", "BG_SUBTLE", "Border visibility on cream (non-text)", True),

        # Chart elements
        ("TEXT_MUTED", "BG_SUBTLE", "Chart tick labels (cream bg)", False),
        ("TEXT_PRIMARY", "BG_SUBTLE", "Chart titles (cream bg)", False),

        # Alternative: navy text on orange
        ("TEXT_PRIMARY", "ACCENT_PRIMARY", "Navy text on orange button", False),
        ("TEXT_SECONDARY", "ACCENT_PRIMARY", "Charcoal text on orange button", False),
    ]

    print("=" * 80)
    print("WCAG 2.1 CONTRAST AUDIT - Current Theme")
    print("=" * 80)
    print()

    results = []
    for fg_name, bg_name, description, is_large in pairs:
        fg = colors[fg_name]
        bg = colors[bg_name]
        ratio = contrast_ratio(fg, bg)
        rating = wcag_rating(ratio, is_large)
        results.append((description, ratio, rating, fg, bg))

        status = "✓" if "PASS" in rating else "✗"
        print(f"{status} {description}")
        print(f"    {fg_name} ({fg}) on {bg_name} ({bg})")
        print(f"    Contrast ratio: {ratio:.2f}:1 | {rating}")
        print()

    # Summary
    print("=" * 80)
    print("SUMMARY")
    print("=" * 80)
    passes = sum(1 for r in results if "PASS" in r[2])
    fails = sum(1 for r in results if "FAIL" in r[2])
    print(f"Total: {len(results)} | Pass: {passes} | Fail: {fails}")

    print()
    print("=" * 80)
    print("FAILING PAIRS (need correction)")
    print("=" * 80)
    for desc, ratio, rating, fg, bg in results:
        if "FAIL" in rating:
            print(f"  - {desc}: {ratio:.2f}:1 (need {'3:1' if 'non-text' in desc else '4.5:1'})")


if __name__ == "__main__":
    main()
