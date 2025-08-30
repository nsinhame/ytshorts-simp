"""
Color utilities for terminal output
"""

class Colors:
    """ANSI color codes for terminal output"""
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    RESET = '\033[0m'

def colored_print(text, color=Colors.WHITE):
    """Print text with color"""
    print(f"{color}{text}{Colors.RESET}")

def format_colored(text, color=Colors.WHITE):
    """Return colored text without printing"""
    return f"{color}{text}{Colors.RESET}"
