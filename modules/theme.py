"""
    Colors, fonts and light/dark themes.

    Other modules read colors as attributes (`from billcal import theme as T; T.BG`)
    so that switching themes with apply_theme() takes effect everywhere.

    Themes support two settings:
        appearance: "light" or "dark"
        palette: "indigo", "ocean", "emerald", "violet",
                "rose", "sunset", "teal", or "slate"

    Usage:
        apply_theme("light", "ocean")
        apply_theme("dark", "rose")
"""

import subprocess
import sys

FONT = {"win32": "Segoe UI", "darwin": "Helvetica Neue"}.get(
    sys.platform, "Helvetica"
)

# ---------------------------------------------------------------------------
# Base themes
# ---------------------------------------------------------------------------

THEMES = {
    "light": dict(
        BG="#f3f4f8", CARD="#ffffff", BORDER="#e5e7eb",
        TEXT="#111827", MUTED="#6b7280",

        PRIMARY="#4f46e5", ACCENT="#4338ca",
        HEADER="#4f46e5", HEADER_SUB="#c7d2fe", NAVY="#1e1b4b",

        GREEN="#059669", GREEN_BG="#d1fae5",
        GREEN_DK="#065f46", MINT="#6ee7b7",

        RED="#dc2626", RED_BG="#fee2e2",
        RED_DK="#991b1b", SALMON="#fca5a5",

        TODAY_BG="#eef2ff", HOVER_BG="#f5f3ff",
        SOFT="#f9fafb", OUTSIDE="#f9fafb", NUM_OUT="#9ca3af",

        FIELD="#ffffff", SELECT="#e0e7ff",
        HEAD_BG="#f3f4f6", AMBER_BG="#fef3c7", AMBER_DK="#92400e",
    ),

    "dark": dict(
        BG="#0b0e14", CARD="#151922", BORDER="#2a3040",
        TEXT="#e5e7eb", MUTED="#8b93a7",

        PRIMARY="#4f46e5", ACCENT="#a5b4fc",
        HEADER="#27235f", HEADER_SUB="#a5b4fc", NAVY="#262270",

        GREEN="#34d399", GREEN_BG="#0f3d2e",
        GREEN_DK="#6ee7b7", MINT="#6ee7b7",

        RED="#f87171", RED_BG="#4a1d1d",
        RED_DK="#fca5a5", SALMON="#fca5a5",

        TODAY_BG="#1e2147", HOVER_BG="#1f2433",
        SOFT="#1b2030", OUTSIDE="#10131a", NUM_OUT="#4b5263",

        FIELD="#0f131b", SELECT="#2f3470",
        HEAD_BG="#1d2230", AMBER_BG="#43320b", AMBER_DK="#fcd34d",
    ),
}


# ---------------------------------------------------------------------------
# Color palettes
# ---------------------------------------------------------------------------

# Each palette defines its primary colors in both light and dark modes.
# Unspecified colors are inherited from the base theme.

PALETTES = {
    "indigo": {
        "light": {
            "PRIMARY": "#4f46e5",
            "ACCENT": "#4338ca",
            "HEADER": "#4f46e5",
            "HEADER_SUB": "#c7d2fe",
            "NAVY": "#1e1b4b",
            "SELECT": "#e0e7ff",
            "TODAY_BG": "#eef2ff",
            "HOVER_BG": "#f5f3ff",
        },
        "dark": {
            "PRIMARY": "#4f46e5",
            "ACCENT": "#a5b4fc",
            "HEADER": "#27235f",
            "HEADER_SUB": "#a5b4fc",
            "NAVY": "#262270",
            "SELECT": "#2f3470",
            "TODAY_BG": "#1e2147",
            "HOVER_BG": "#1f2433",
        },
    },

    "ocean": {
        "light": {
            "PRIMARY": "#2563eb",
            "ACCENT": "#1d4ed8",
            "HEADER": "#1d4ed8",
            "HEADER_SUB": "#bfdbfe",
            "NAVY": "#172554",
            "SELECT": "#dbeafe",
            "TODAY_BG": "#eff6ff",
            "HOVER_BG": "#dbeafe",
        },
        "dark": {
            "PRIMARY": "#3b82f6",
            "ACCENT": "#93c5fd",
            "HEADER": "#1e3a8a",
            "HEADER_SUB": "#93c5fd",
            "NAVY": "#172554",
            "SELECT": "#1e3a5f",
            "TODAY_BG": "#172b49",
            "HOVER_BG": "#1c304f",
        },
    },

    "emerald": {
        "light": {
            "PRIMARY": "#059669",
            "ACCENT": "#047857",
            "HEADER": "#047857",
            "HEADER_SUB": "#a7f3d0",
            "NAVY": "#064e3b",
            "SELECT": "#d1fae5",
            "TODAY_BG": "#ecfdf5",
            "HOVER_BG": "#d1fae5",
        },
        "dark": {
            "PRIMARY": "#10b981",
            "ACCENT": "#6ee7b7",
            "HEADER": "#064e3b",
            "HEADER_SUB": "#6ee7b7",
            "NAVY": "#022c22",
            "SELECT": "#134e3a",
            "TODAY_BG": "#10382d",
            "HOVER_BG": "#174436",
        },
    },

    "violet": {
        "light": {
            "PRIMARY": "#7c3aed",
            "ACCENT": "#6d28d9",
            "HEADER": "#6d28d9",
            "HEADER_SUB": "#ddd6fe",
            "NAVY": "#2e1065",
            "SELECT": "#ede9fe",
            "TODAY_BG": "#f5f3ff",
            "HOVER_BG": "#ede9fe",
        },
        "dark": {
            "PRIMARY": "#8b5cf6",
            "ACCENT": "#c4b5fd",
            "HEADER": "#3b1d70",
            "HEADER_SUB": "#c4b5fd",
            "NAVY": "#2e1065",
            "SELECT": "#38265e",
            "TODAY_BG": "#282044",
            "HOVER_BG": "#342750",
        },
    },

    "rose": {
        "light": {
            "PRIMARY": "#e11d48",
            "ACCENT": "#be123c",
            "HEADER": "#be123c",
            "HEADER_SUB": "#fecdd3",
            "NAVY": "#4c0519",
            "SELECT": "#ffe4e6",
            "TODAY_BG": "#fff1f2",
            "HOVER_BG": "#ffe4e6",
        },
        "dark": {
            "PRIMARY": "#f43f5e",
            "ACCENT": "#fda4af",
            "HEADER": "#881337",
            "HEADER_SUB": "#fda4af",
            "NAVY": "#4c0519",
            "SELECT": "#51202e",
            "TODAY_BG": "#351c29",
            "HOVER_BG": "#472330",
        },
    },

    "sunset": {
        "light": {
            "PRIMARY": "#ea580c",
            "ACCENT": "#c2410c",
            "HEADER": "#c2410c",
            "HEADER_SUB": "#fed7aa",
            "NAVY": "#431407",
            "SELECT": "#ffedd5",
            "TODAY_BG": "#fff7ed",
            "HOVER_BG": "#ffedd5",
        },
        "dark": {
            "PRIMARY": "#f97316",
            "ACCENT": "#fdba74",
            "HEADER": "#7c2d12",
            "HEADER_SUB": "#fdba74",
            "NAVY": "#431407",
            "SELECT": "#542d1b",
            "TODAY_BG": "#35251b",
            "HOVER_BG": "#493020",
        },
    },

    "teal": {
        "light": {
            "PRIMARY": "#0d9488",
            "ACCENT": "#0f766e",
            "HEADER": "#0f766e",
            "HEADER_SUB": "#99f6e4",
            "NAVY": "#042f2e",
            "SELECT": "#ccfbf1",
            "TODAY_BG": "#f0fdfa",
            "HOVER_BG": "#ccfbf1",
        },
        "dark": {
            "PRIMARY": "#14b8a6",
            "ACCENT": "#5eead4",
            "HEADER": "#134e4a",
            "HEADER_SUB": "#5eead4",
            "NAVY": "#042f2e",
            "SELECT": "#164e49",
            "TODAY_BG": "#143b37",
            "HOVER_BG": "#1a4944",
        },
    },

    "slate": {
        "light": {
            "PRIMARY": "#475569",
            "ACCENT": "#334155",
            "HEADER": "#334155",
            "HEADER_SUB": "#cbd5e1",
            "NAVY": "#0f172a",
            "SELECT": "#e2e8f0",
            "TODAY_BG": "#f1f5f9",
            "HOVER_BG": "#e2e8f0",
        },
        "dark": {
            "PRIMARY": "#64748b",
            "ACCENT": "#cbd5e1",
            "HEADER": "#334155",
            "HEADER_SUB": "#cbd5e1",
            "NAVY": "#0f172a",
            "SELECT": "#334155",
            "TODAY_BG": "#222d3c",
            "HOVER_BG": "#293647",
        },
    },
}

# ---------------------------------------------------------------------------
# Theme management
# ---------------------------------------------------------------------------

CURRENT_MODE = "light"
CURRENT_PALETTE = "indigo"


def apply_theme(name="light", palette=None):
    """Apply an appearance and color palette globally.

    Args:
        name: "light" or "dark".
        palette: One of the available PALETTES. Defaults to current palette.

    Examples:
        apply_theme("light", "ocean")
        apply_theme("dark", "violet")
        apply_theme("light")  # Change appearance, keep current palette.
    """
    global CURRENT_MODE, CURRENT_PALETTE

    if name not in THEMES:
        raise ValueError(
            f"Unknown theme '{name}'. Choose from: {', '.join(THEMES)}"
        )

    if palette is None:
        palette = CURRENT_PALETTE

    if palette not in PALETTES:
        raise ValueError(
            f"Unknown palette '{palette}'. Choose from: {', '.join(PALETTES)}"
        )

    CURRENT_MODE = name
    CURRENT_PALETTE = palette

    # Start with the base appearance.
    colors = THEMES[name].copy()

    # Override the palette-specific colors.
    colors.update(PALETTES[palette][name])

    # Update module-level attributes so other modules see the changes.
    globals().update(colors)


def available_palettes():
    """Return the available color palette names."""
    return list(PALETTES.keys())


def get_theme():
    """Return a copy of the currently active theme."""
    return {
        key: globals()[key]
        for key in THEMES[CURRENT_MODE]
    }


# Apply default theme.
apply_theme("dark", "teal")


# ---------------------------------------------------------------------------
# Semantic colors
# ---------------------------------------------------------------------------

def chip_colors(kind):
    """(background, text) colors for a calendar chip of this kind."""
    if kind == "Paycheck":
        return GREEN_BG, GREEN_DK
    if kind == "Bill":
        return RED_BG, RED_DK
    return AMBER_BG, AMBER_DK


def shade(color, f=0.9):
    """Darken a hex color by multiplying its RGB values."""
    r, g, b = (int(color[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % tuple(
        min(255, int(v * f)) for v in (r, g, b)
    )

# ---------------------------------------------------------------------------
# System appearance detection
# ---------------------------------------------------------------------------

def system_theme():
    try:
        if sys.platform == "win32":
            import winreg
            key = r"Software\Microsoft\Windows\CurrentVersion\Themes\Personalize"
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, key) as k:
                return (
                    "light"
                    if winreg.QueryValueEx(k, "AppsUseLightTheme")[0]
                    else "dark"
                )

        out = subprocess.run(
            ["gsettings", "get", "org.gnome.desktop.interface", "color-scheme"],
            capture_output=True,
            text=True,
        ).stdout
        return "dark" if "dark" in out else "light"

    except Exception:
        return "light"