"""
themes.py (v7)
---------------
Theme variables and Plotly presets.
"""

import plotly.express as px

PALETTES: dict[str, list[str]] = {
    "biswa"  : ["#F5C71A", "#F39C12", "#E67E22", "#10B981", "#06B6D4", "#3A86FF", "#EC4899", "#8B5CF6", "#9B59B6", "#16A085"],
    "Bold"  : px.colors.qualitative.Bold,
    "Vivid" : px.colors.qualitative.Vivid,
    "Pastel": px.colors.qualitative.Pastel,
    "Dark24": px.colors.qualitative.Dark24,
    "Set3"  : px.colors.qualitative.Set3,
    "Neon"  : ["#FF006E", "#FB5607", "#FFBE0B", "#3A86FF", "#8338EC", "#06D6A0", "#FF595E", "#1982C4"],
}

THEME_VARS = {
    "dark": {
        "bg-base": "#060709",
        "bg-gradient": "radial-gradient(circle at 15% 50%, rgba(245, 199, 26, 0.05), transparent 25%), radial-gradient(circle at 85% 30%, rgba(212, 163, 19, 0.05), transparent 25%)",
        "bg-card": "rgba(13, 14, 18, 0.6)",
        "bg-card2": "rgba(22, 23, 28, 0.75)",
        "bg-input": "rgba(18, 19, 22, 0.8)",
        "border": "rgba(245, 199, 26, 0.08)",
        "border-lite": "rgba(255, 255, 255, 0.03)",
        "primary": "#F5C71A",
        "primary-dark": "#D4A313",
        "primary-glow": "rgba(245, 199, 26, 0.35)",
        "primary-01": "rgba(245, 199, 26, 0.01)",
        "primary-05": "rgba(245, 199, 26, 0.05)",
        "primary-07": "rgba(245, 199, 26, 0.07)",
        "primary-08": "rgba(245, 199, 26, 0.08)",
        "primary-10": "rgba(245, 199, 26, 0.10)",
        "primary-15": "rgba(245, 199, 26, 0.15)",
        "primary-20": "rgba(245, 199, 26, 0.20)",
        "success": "#10B981",
        "warning": "#F59E0B",
        "warning-01": "rgba(245, 158, 11, 0.01)",
        "warning-07": "rgba(245, 158, 11, 0.07)",
        "warning-08": "rgba(245, 158, 11, 0.08)",
        "warning-20": "rgba(245, 158, 11, 0.20)",
        "danger": "#EF4444",
        "cyan": "#06B6D4",
        "purple": "#EAB308",
        "text": "#F3F4F6",
        "text-muted": "#9CA3AF",
        "text-dim": "#6B7280",
        "shadow-sm": "0 4px 24px -1px rgba(0,0,0,0.6)",
        "shadow-md": "0 8px 32px -1px rgba(0,0,0,0.7)",
        "sidebar-bg": "rgba(8, 9, 11, 0.7)",
        "glass-blur": "blur(18px)"
    },
    "light": {
        "bg-base": "#F6F7FA",
        "bg-gradient": "radial-gradient(circle at 15% 50%, rgba(212, 163, 19, 0.04), transparent 30%), radial-gradient(circle at 85% 30%, rgba(245, 199, 26, 0.04), transparent 30%)",
        "bg-card": "rgba(255, 255, 255, 0.96)",
        "bg-card2": "rgba(243, 244, 248, 0.96)",
        "bg-input": "#ffffff",
        "border": "rgba(212, 163, 19, 0.15)",
        "border-lite": "rgba(0, 0, 0, 0.04)",
        "primary": "#D4A313",
        "primary-dark": "#B3860F",
        "primary-glow": "rgba(212, 163, 19, 0.2)",
        "primary-01": "rgba(212, 163, 19, 0.01)",
        "primary-05": "rgba(212, 163, 19, 0.05)",
        "primary-07": "rgba(212, 163, 19, 0.07)",
        "primary-08": "rgba(212, 163, 19, 0.08)",
        "primary-10": "rgba(212, 163, 19, 0.10)",
        "primary-15": "rgba(212, 163, 19, 0.15)",
        "primary-20": "rgba(212, 163, 19, 0.20)",
        "success": "#059669",
        "warning": "#D97706",
        "warning-01": "rgba(217, 119, 6, 0.01)",
        "warning-07": "rgba(217, 119, 6, 0.07)",
        "warning-08": "rgba(217, 119, 6, 0.08)",
        "warning-20": "rgba(217, 119, 6, 0.20)",
        "danger": "#DC2626",
        "cyan": "#0891B2",
        "purple": "#B3860F",
        "text": "#1F2937",
        "text-muted": "#4B5563",
        "text-dim": "#9CA3AF",
        "shadow-sm": "0 4px 24px -1px rgba(0,0,0,0.06)",
        "shadow-md": "0 8px 32px -1px rgba(0,0,0,0.08)",
        "sidebar-bg": "rgba(255, 255, 255, 0.94)",
        "glass-blur": "blur(18px)"
    }
}

def get_layout(dark: bool = False, title: str = "") -> dict:
    bg   = "rgba(0,0,0,0)"
    vars = THEME_VARS["dark" if dark else "light"]
    font_color = vars["text"]
    grid_color = vars["border-lite"]
    hover_bg   = vars["bg-card2"]

    return dict(
        title         = dict(text=title, font=dict(size=14, color=font_color), x=0.02),
        font          = dict(family="Plus Jakarta Sans, system-ui, sans-serif", size=12, color=font_color),
        plot_bgcolor  = bg,
        paper_bgcolor = bg,
        hoverlabel    = dict(bgcolor=hover_bg, font_color=font_color, font_size=13, bordercolor=vars["border"]),
        margin        = dict(t=20, b=55, l=55, r=20),
        legend        = dict(bgcolor="rgba(0,0,0,0.05)", bordercolor=vars["border"], borderwidth=1, font=dict(color=font_color, size=11)),
        xaxis = dict(showgrid=False, tickangle=-30, color=font_color, linecolor=vars["border"]),
        yaxis = dict(showgrid=True, gridcolor=grid_color, color=font_color),
    )

def get_palette(name: str) -> list[str]:
    return PALETTES.get(name, PALETTES["biswa"])
