"""
HTTP fetching functionality for webexec package.
"""

import urllib.request
import urllib.error
from typing import Optional
from .cache import get_cache

def fetch_content(url: str, timeout: int = 10, cache: bool = False) -> str:
    """
    Fetch content from a URL.
    
    Args:
        url: The URL to fetch from
        timeout: Request timeout in seconds
        cache: Whether to use cached content if available
        
    Returns:
        The fetched content as string
        
    Raises:
        RuntimeError: If the request fails
    """
    if cache:
        cached_content = get_cache().get(url)
        if cached_content is not None:
            return cached_content
    
    try:
        req = urllib.request.Request(url)
        req.add_header('User-Agent', 'webexec/1.0')
        
        with urllib.request.urlopen(req, timeout=timeout) as response:
            if response.status != 200:
                raise RuntimeError(f"HTTP {response.status}: Failed to fetch {url}")
            
            content = response.read().decode('utf-8')
            
            if cache:
                get_cache().set(url, content)
            
            return content
            
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: Failed to fetch {url}")
    except urllib.error.URLError as e:
        raise RuntimeError(f"Network error: Failed to fetch {url} - {e.reason}")
    except UnicodeDecodeError:
        raise RuntimeError(f"Invalid content encoding: {url} does not contain valid UTF-8 text")
    except Exception as e:
        raise RuntimeError(f"Unexpected error fetching {url}: {e}")
