import re
from urllib import request

def is_valid_url(url: str, allow_internet: bool = False) -> bool:
    """
    Validate a URL using a positive approach with optional internet check.
    
    Checks in order:
    1. Domain-based URL regex (supports http, https, ftp, optional www, ports, paths, queries, fragments)
    2. IP-based URL regex (supports http, https, ftp with IPv4 addresses and optional ports/paths)
    3. Optional internet check using HEAD request if both regexes fail and allow_internet=True

    Args:
        url (str): URL string to validate
        allow_internet (bool, default=False): If True, will try to make an HTTP HEAD request
        to see if the URL actually exists.
        
    Returns:
        bool: True if URL is valid or exists; False otherwise.
    """

    if not isinstance(url, str) or not url.strip():
        return False

    # Domain-based URL pattern
    domain_pattern = re.compile(
        r"^(?:(?:http|ftp)s?://)?"        # optional scheme
        r"[^./-]"
        r"(?:www\.)?"                     # optional www
        r"(?:[a-zA-Z0-9-]+[^\s#%?-]\.)+"  # domain
        r"[a-zA-Z]{2,200}"                # TLD
        r"(?::\d{2,5})?"                  # optional port
        r"(?P<path>/[^\s]*)?$"            # optional path, query, fragment
    )

    # IP-based URL pattern
    ip_pattern = re.compile(
        r"^(?:(http|ftp)s?://)?"        # optional sceme
        r"(?:\d{1,3}\.){3}\d{1,3}"      # IPv4
        r"(?::\d+)?"
        r"(?:/[^\s]*)?$"
    )
    

    # Positive checks
    if result := domain_pattern.match(url):
        
        # Checking if only a word. e.g. example
        if re.match(r"^[\w]+$", url):
            return False
        
        # check if has two dot in a row
        if re.search(r"\.{2,}", url):
            return False
        
        path = result.group('path')
        if path and '//' in path:
            return False
        
        return True
    
    # ip url check
    if ip_pattern.match(url):
        return True

    # Optional internet existence check
    if allow_internet:
        try:
            # Prepare HEAD request
            req = request.Request(url, method='HEAD')
            with request.urlopen(req, timeout=5) as response:
                return response.status < 400
        except Exception:
            return False

    return False
