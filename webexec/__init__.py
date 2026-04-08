"""
webexec - Fetch and execute Python scripts from any raw URL.

Created by ZeroTeam.
"""

from .executor import run, load, run_all, watch
from .utils import preview, install_imports
from .fetcher import fetch_content
from .cache import clear_cache

# Export all public functions
__all__ = [
    'run',
    'load', 
    'fetch',
    'clear_cache',
    'watch',
    'run_all',
    'preview',
    'install_imports'
]

# Alias fetch_content to fetch for the public API
fetch = fetch_content

__version__ = "1.0.0"
__author__ = "ZeroTeam"
