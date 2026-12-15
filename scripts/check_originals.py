"""Check that every original file the site links to still answers.

Usage: check_originals.py
Asks each address of the original-files page over the network; the build and
the tests never do. Exit 1 lists the addresses that do not answer 200.
"""

import sys
import urllib.error
import urllib.request
from pathlib import Path

from gen_pages import original_urls

TIMEOUT = 30
AGENT = "semantic-desktop-link-check"


def status(url):
    """Return the status of a GET that follows redirects, or the error text."""
    request = urllib.request.Request(url, headers={"User-Agent": AGENT})
    try:
        with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
            response.read(1)
            return response.status
    except urllib.error.HTTPError as error:
        return error.code
    except OSError as error:
        return str(error.reason if hasattr(error, "reason") else error)


def failures(urls):
    """Return one line for each address that does not answer 200."""
    found = []
    for url in urls:
        answer = status(url)
        if answer != 200:
            found.append(f"{url}: {answer}")
    return found


def main(argv):
    # A check with no options, so no CLI framework dependency.
    if argv:
        print("usage: check_originals.py", file=sys.stderr)
        return 2
    urls = original_urls(Path.cwd())
    found = failures(urls)
    for line in found:
        print(line, file=sys.stderr)
    print(f"links={len(urls)} failures={len(found)}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
