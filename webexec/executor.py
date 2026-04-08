"""
Execution functionality for webexec package.
"""

import time
import threading
import types
import importlib.util
from typing import List, Optional, Dict, Any
from .fetcher import fetch_content

def run(url: str, *, timeout: int = 10, cache: bool = False, globals_: Optional[Dict[str, Any]] = None) -> None:
    """
    Fetch and execute a Python script from a URL.
    
    Args:
        url: The URL to fetch the script from
        timeout: Request timeout in seconds
        cache: Whether to use cached content if available
        globals_: Global variables to use during execution
    """
    content = fetch_content(url, timeout=timeout, cache=cache)
    
    if globals_ is None:
        globals_ = {}
    
    exec(content, globals_)

def load(url: str, module_name: Optional[str] = None, *, timeout: int = 10, cache: bool = False) -> types.ModuleType:
    """
    Fetch a script from a URL and return it as an importable module.
    
    Args:
        url: The URL to fetch the script from
        module_name: Name for the created module (auto-generated if None)
        timeout: Request timeout in seconds
        cache: Whether to use cached content if available
        
    Returns:
        A module object containing the fetched script
    """
    content = fetch_content(url, timeout=timeout, cache=cache)
    
    if module_name is None:
        module_name = f"webexec_module_{hash(url) % 1000000}"
    
    spec = importlib.util.spec_from_loader(module_name, loader=None)
    module = importlib.util.module_from_spec(spec)
    
    exec(content, module.__dict__)
    
    return module

def run_all(urls: List[str], *, timeout: int = 10, cache: bool = False, globals_: Optional[Dict[str, Any]] = None) -> None:
    """
    Fetch and run multiple scripts in order.
    
    Args:
        urls: List of URLs to fetch and execute
        timeout: Request timeout in seconds
        cache: Whether to use cached content if available
        globals_: Global variables to use during execution
    """
    if globals_ is None:
        globals_ = {}
    
    for url in urls:
        run(url, timeout=timeout, cache=cache, globals_=globals_)

def watch(url: str, interval: int = 60, *, timeout: int = 10, cache: bool = False, globals_: Optional[Dict[str, Any]] = None) -> threading.Thread:
    """
    Re-fetch and re-run a script every X seconds in a background thread.
    
    Args:
        url: The URL to watch
        interval: Interval in seconds between re-runs
        timeout: Request timeout in seconds
        cache: Whether to use cached content if available
        globals_: Global variables to use during execution
        
    Returns:
        The background thread object
    """
    def watch_loop():
        while True:
            try:
                run(url, timeout=timeout, cache=False, globals_=globals_)  # Don't use cache for watching
            except Exception as e:
                print(f"Error watching {url}: {e}")
            time.sleep(interval)
    
    thread = threading.Thread(target=watch_loop, daemon=True)
    thread.start()
    return thread
