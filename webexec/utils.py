"""
Utility functions for webexec package.
"""

import ast
import os
import subprocess
import sys
from typing import Optional, List, Set
from .fetcher import fetch_content

def preview(url: str, *, timeout: int = 10, cache: bool = False) -> None:
    """
    Print the source code from a URL without executing it.
    
    Args:
        url: The URL to preview
        timeout: Request timeout in seconds
        cache: Whether to use cached content if available
    """
    content = fetch_content(url, timeout=timeout, cache=cache)
    print(content)

def install_imports(url: str, *, timeout: int = 10, cache: bool = False, upgrade: bool = False, user: bool = False) -> List[str]:
    """
    Detect and install missing imports from a remote script.
    
    Args:
        url: The URL to analyze and install imports for
        timeout: Request timeout in seconds
        cache: Whether to use cached content if available
        upgrade: Whether to upgrade existing packages
        user: Whether to install in user site-packages
        
    Returns:
        List of packages that were attempted to install
        
    Raises:
        RuntimeError: If URL fetch fails or pip installation encounters errors
    """
    content = fetch_content(url, timeout=timeout, cache=cache)
    
    # Parse the AST to find all import statements
    try:
        tree = ast.parse(content)
    except SyntaxError as e:
        raise RuntimeError(f"Invalid Python syntax in {url}: {e}")
    
    # Extract imported module names
    imported_modules = set()
    
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                # Get the top-level package name
                module_name = alias.name.split('.')[0]
                imported_modules.add(module_name)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                # Get the top-level package name
                module_name = node.module.split('.')[0]
                imported_modules.add(module_name)
    
    # Filter out standard library modules
    stdlib_modules = {
        'argparse', 'array', 'asyncio', 'base64', 'binascii', 'bisect', 'builtins',
        'calendar', 'cgi', 'cgitb', 'codecs', 'collections', 'colorsys', 'compileall',
        'concurrent', 'configparser', 'contextlib', 'copy', 'copyreg', 'csv',
        'ctypes', 'datetime', 'decimal', 'difflib', 'dis', 'doctest', 'email',
        'enum', 'errno', 'faulthandler', 'fcntl', 'filecmp', 'fileinput', 'fnmatch',
        'fractions', 'ftplib', 'functools', 'gc', 'getopt', 'getpass', 'gettext',
        'glob', 'grp', 'gzip', 'hashlib', 'heapq', 'hmac', 'html', 'http',
        'imaplib', 'imghdr', 'imp', 'importlib', 'inspect', 'io', 'ipaddress',
        'itertools', 'json', 'keyword', 'linecache', 'locale', 'logging',
        'lzma', 'mailbox', 'mailcap', 'marshal', 'math', 'mimetypes', 'mmap',
        'modulefinder', 'multiprocessing', 'netrc', 'nntplib', 'numbers',
        'operator', 'os', 'ossaudiodev', 'pathlib', 'pdb', 'pickle', 'pickletools',
        'pipes', 'pkgutil', 'platform', 'plistlib', 'poplib', 'posix', 'pprint',
        'profile', 'pstats', 'pty', 'pwd', 'py_compile', 'pyclbr', 'pydoc',
        'queue', 'quopri', 'random', 're', 'readline', 'reprlib', 'resource',
        'rlcompleter', 'runpy', 'sched', 'secrets', 'select', 'selectors', 'shelve',
        'shlex', 'shutil', 'signal', 'site', 'smtpd', 'smtplib', 'sndhdr', 'socket',
        'socketserver', 'sqlite3', 'ssl', 'stat', 'statistics', 'string',
        'stringprep', 'struct', 'subprocess', 'sunau', 'symbol', 'symtable',
        'sys', 'sysconfig', 'syslog', 'tabnanny', 'tarfile', 'telnetlib', 'tempfile',
        'termios', 'textwrap', 'threading', 'time', 'timeit', 'tkinter', 'token',
        'tokenize', 'trace', 'traceback', 'tracemalloc', 'tty', 'turtle', 'types',
        'typing', 'unicodedata', 'unittest', 'urllib', 'uu', 'uuid', 'venv',
        'warnings', 'wave', 'weakref', 'webbrowser', 'winreg', 'winsound',
        'wsgiref', 'xdrlib', 'xml', 'xmlrpc', 'zipapp', 'zipfile', 'zipimport',
        'zlib'
    }
    
    # Filter out standard library and local modules
    third_party_modules = []
    for module in imported_modules:
        if module not in stdlib_modules and not module.startswith('_'):
            # Check if module is already installed
            try:
                __import__(module)
                if upgrade:
                    third_party_modules.append(module)
            except ImportError:
                third_party_modules.append(module)
    
    # Install missing packages
    installed_packages = []
    
    if third_party_modules:
        pip_cmd = [sys.executable, '-m', 'pip', 'install']
        
        if upgrade:
            pip_cmd.append('--upgrade')
        if user:
            pip_cmd.append('--user')
            
        for package in third_party_modules:
            try:
                install_cmd = pip_cmd + [package]
                result = subprocess.run(
                    install_cmd,
                    capture_output=True,
                    text=True,
                    check=True
                )
                installed_packages.append(package)
                print(f"✓ Installed {package}")
            except subprocess.CalledProcessError as e:
                print(f"✗ Failed to install {package}: {e.stderr}")
                raise RuntimeError(f"Failed to install {package}: {e.stderr}")
    
    return installed_packages
