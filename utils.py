"""
Utility functions for mplayer application
Provides colored output and helper functions
"""

from colorama import Fore, Style, init
import os
import sys

# Initialize colorama for Windows support
init(autoreset=True)


def print_success(message):
    """Print success message in green"""
    print(f"{Fore.GREEN}✓ {message}{Style.RESET_ALL}")


def print_error(message):
    """Print error message in red"""
    print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")


def print_info(message):
    """Print info message in blue"""
    print(f"{Fore.CYAN}ℹ {message}{Style.RESET_ALL}")


def print_warning(message):
    """Print warning message in yellow"""
    print(f"{Fore.YELLOW}⚠ {message}{Style.RESET_ALL}")


def print_header(message):
    """Print header message in magenta"""
    print(f"\n{Fore.MAGENTA}{'=' * 60}")
    print(f"{Fore.MAGENTA}{message.center(60)}")
    print(f"{Fore.MAGENTA}{'=' * 60}{Style.RESET_ALL}\n")


def ensure_directories():
    """Ensure cache and saved directories exist"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    cache_dir = os.path.join(base_dir, 'cache')
    saved_dir = os.path.join(base_dir, 'saved')
    
    os.makedirs(cache_dir, exist_ok=True)
    os.makedirs(saved_dir, exist_ok=True)
    
    return cache_dir, saved_dir


def get_base_dir():
    """Get the base directory of the application"""
    return os.path.dirname(os.path.abspath(__file__))


def format_size(bytes_size):
    """Format bytes to human-readable size"""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if bytes_size < 1024.0:
            return f"{bytes_size:.2f} {unit}"
        bytes_size /= 1024.0
    return f"{bytes_size:.2f} TB"


def clear_screen():
    """Clear the terminal screen"""
    os.system('cls' if os.name == 'nt' else 'clear')
