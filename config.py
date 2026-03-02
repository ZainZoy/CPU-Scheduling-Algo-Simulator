# CPU Scheduling Simulator - Configuration
# Authors: Zain Zoy (271057018), Aman Ali (271060136)
# Session: Fall 2025, Section: C

# Dark theme colors
DARK_COLORS = {
    'background': '#1E1E1E',
    'card_bg': '#2D2D30',
    'text_primary': '#FFFFFF',
    'text_secondary': '#CCCCCC',
    'accent_blue': '#007ACC',
    'accent_green': '#4EC9B0',
    'accent_orange': '#CE9178',
    'accent_purple': '#C586C0',
    'accent_yellow': '#DCDCAA',
    'accent_red': '#F44747',
    'border': '#3E3E42',
    'success': '#6A9955',
    'warning': '#FFCC02',
    'entry_bg': '#FFFFFF',
    'entry_fg': '#000000'
}

# Light theme colors
LIGHT_COLORS = {
    'background': '#F5F5F5',
    'card_bg': '#FFFFFF',
    'text_primary': '#2D2D30',
    'text_secondary': '#666666',
    'accent_blue': '#0078D4',
    'accent_green': '#107C10',
    'accent_orange': '#D83B01',
    'accent_purple': '#5C2D91',
    'accent_yellow': '#FF8C00',
    'accent_red': '#D13438',
    'border': '#E1E1E1',
    'success': '#107C10',
    'warning': '#FF8C00',
    'entry_bg': '#FFFFFF',
    'entry_fg': '#000000'
}

# Current theme (default to dark)
current_theme = "dark"
COLORS = DARK_COLORS.copy()

def toggle_theme():
    """Toggle between dark and light themes"""
    global current_theme, COLORS
    if current_theme == "dark":
        current_theme = "light"
        COLORS.update(LIGHT_COLORS)
    else:
        current_theme = "dark"
        COLORS.update(DARK_COLORS)
    return current_theme

def get_current_theme():
    """Get the current theme name"""
    return current_theme

def get_process_color(pid):
    """Get color for process visualization"""
    colors = [COLORS['accent_blue'], COLORS['accent_green'], COLORS['accent_orange'], 
             COLORS['accent_purple'], COLORS['accent_yellow'], COLORS['accent_red'],
             '#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4']
    return colors[(pid - 1) % len(colors)]