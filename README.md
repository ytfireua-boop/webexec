# webexec

Fetch and execute Python scripts from any raw URL.

Created by ZeroTeam.

## Installation

```bash
pip install webexec
```

## Core Functions

### `webexec.run(url, *, timeout=10, cache=False, globals_=None)`

Fetch and execute a Python script from a URL.

```python
import webexec

# Execute a script from Pastebin
webexec.run("https://pastebin.com/raw/abc123")

# Execute with custom globals
my_globals = {"name": "Alice"}
webexec.run("https://example.com/script.py", globals_=my_globals)

# Use caching
webexec.run("https://example.com/script.py", cache=True)
```

### `webexec.load(url, module_name=None, *, timeout=10, cache=False)`

Fetch a script and return it as an importable module.

```python
import webexec

# Load as module
mod = webexec.load("https://raw.githubusercontent.com/user/repo/main/script.py")
print(mod.hello_world())

# Load with custom module name
utils = webexec.load("https://raw.githubusercontent.com/user/repo/main/utils.py", module_name="myutils")
utils.helper_function()
```

### `webexec.fetch(url, *, timeout=10, cache=False)`

Return source code as string without executing.

```python
import webexec

# Get source code
source = webexec.fetch("https://raw.githubusercontent.com/user/repo/main/script.py")
print(source)
```

### `webexec.clear_cache()`

Clear the in-memory cache.

```python
import webexec

# Clear cached content
webexec.clear_cache()
```

## Extra Functions

### `webexec.watch(url, interval=60)`

Re-fetch and re-run a script every X seconds automatically.

```python
import webexec
import time

# Watch a script every 30 seconds
thread = webexec.watch("https://raw.githubusercontent.com/user/repo/main/monitor.py", interval=30)

# Keep the main thread alive
try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("Stopped watching")
```

### `webexec.run_all([url1, url2, url3])`

Fetch and run multiple scripts in order.

```python
import webexec

# Run multiple scripts
urls = [
    "https://raw.githubusercontent.com/user/repo/main/setup.py",
    "https://raw.githubusercontent.com/user/repo/main/main.py",
    "https://raw.githubusercontent.com/user/repo/main/cleanup.py"
]
webexec.run_all(urls)
```

### `webexec.preview(url)`

Print the source code without executing it.

```python
import webexec

# Preview a script
webexec.preview("https://raw.githubusercontent.com/user/repo/main/script.py")
```

### `webexec.install_imports(url, *, timeout=10, cache=False, upgrade=False, user=False)`

Detect and install missing imports from a remote script.

```python
import webexec

# Install missing dependencies
installed = webexec.install_imports("https://raw.githubusercontent.com/user/repo/main/script.py")
print(f"Installed packages: {installed}")

# Install with upgrade and user flags
webexec.install_imports("https://raw.githubusercontent.com/user/repo/main/script.py", 
                       upgrade=True, user=True)
```

## URL Examples

The package works with any raw URL that returns Python code:

### GitHub Raw URLs
```python
webexec.run("https://raw.githubusercontent.com/username/repository/main/script.py")
```

### Pastebin Raw URLs
```python
webexec.run("https://pastebin.com/raw/abc123def")
```

### Any Raw URL
```python
webexec.run("https://example.com/files/myscript.py")
```

## Error Handling

The package raises clear `RuntimeError` exceptions when:

- URL is not reachable
- HTTP status code is not 200
- Content is not valid UTF-8 text
- Network errors occur

```python
import webexec

try:
    webexec.run("https://example.com/nonexistent.py")
except RuntimeError as e:
    print(f"Error: {e}")
```

## Caching

Enable caching to avoid re-fetching the same URL:

```python
import webexec

# First call fetches from URL
webexec.run("https://example.com/script.py", cache=True)

# Subsequent calls use cached content
webexec.run("https://example.com/script.py", cache=True)

# Clear cache when needed
webexec.clear_cache()
```

## License

MIT License - see LICENSE file for details.
