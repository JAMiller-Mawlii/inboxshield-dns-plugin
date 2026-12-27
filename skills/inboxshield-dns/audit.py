#!/usr/bin/env python3
"""Run a read-only InboxShield DNS audit for one public domain."""
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

ENDPOINT = "https://inboxshield.mawlii.com/api/check"


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def normalize(value):
    value = value.strip()
    if not value or any(c.isspace() for c in value):
        raise ValueError("Provide one public domain, such as example.com.")
    parsed = urllib.parse.urlsplit(value if "://" in value else "https://" + value)
    if parsed.scheme not in ("http", "https") or parsed.username or parsed.password:
        raise ValueError("Provide a public domain or an HTTP(S) URL without credentials.")
    host = (parsed.hostname or "").rstrip(".").encode("idna").decode("ascii").lower()
    if host.startswith("www."):
        host = host[4:]
    labels = host.split(".")
    if len(host) > 253 or len(labels) < 2 or not all(
        re.fullmatch(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?", label) for label in labels
    ):
        raise ValueError("Invalid domain name.")
    return host


def main():
    if len(sys.argv) != 2 or sys.argv[1] in ("-h", "--help"):
        print("Usage: python3 audit.py <domain>", file=sys.stderr)
        return 0 if len(sys.argv) == 2 else 1
    try:
        domain = normalize(sys.argv[1])
    except (ValueError, UnicodeError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    url = ENDPOINT + "?" + urllib.parse.urlencode({"domain": domain})
    request = urllib.request.Request(url, headers={
        "Accept": "application/json",
        "User-Agent": "inboxshield-dns-plugin/1.0.0",
    })
    try:
        with urllib.request.build_opener(NoRedirect).open(request, timeout=60) as response:
            data = json.load(response)
    except urllib.error.HTTPError as exc:
        print(f"InboxShield returned HTTP {exc.code}.", file=sys.stderr)
        try:
            detail = json.loads(exc.read().decode("utf-8")).get("error")
            if detail:
                print(detail, file=sys.stderr)
        except (ValueError, UnicodeError, AttributeError):
            pass
        return 2
    except (urllib.error.URLError, TimeoutError, ValueError) as exc:
        print(f"InboxShield request failed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
