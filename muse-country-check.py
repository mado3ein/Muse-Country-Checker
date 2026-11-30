#!/usr/bin/env python3
"""
Muse Country Checker - tells you whether Muse works on your connection or not.

Usage:
    python3 muse-country-check.py            (test your own connection)
    python3 muse-country-check.py 1.2.3.4    (check a specific IP)

Standard library only - nothing to install.

Based on official Muse information, Muse is currently available only in:
United States (US), Canada (CA), Japan (JP), Singapore (SG).
Everywhere else is waitlist-only.

The country alone is not enough: if your connection exits through a VPN or a
datacenter (for example an AWS server or a VPN exit node), Meta detects it
and you still get the waitlist screen. So this script gives a straight answer:

- Supported country + clean residential IP  -> country YES, connection YES.
- Supported country + VPN / datacenter IP   -> country YES, connection NO:
  the country itself is fine, the VPN pipe is the problem - a home
  connection in that same country works.
- Any other country                         -> country NO, connection NO.

The verdict is about STARTING (joining) Muse. An existing Muse account can
still work on a connection this script marks NO - the region gate is at
sign-up, not on every visit.

Detection uses TWO independent databases (ip-api.com and proxycheck.io).
Existing accounts are not tested: whether an existing account works from a
given connection can only be checked by signing in at muse.ai.
"""

import json
import sys
import urllib.request

SUPPORTED = {"US": "United States", "CA": "Canada", "JP": "Japan", "SG": "Singapore"}

ALIASES = {
    "us": "US", "usa": "US", "united states": "US", "america": "US",
    "ca": "CA", "canada": "CA",
    "jp": "JP", "japan": "JP",
    "sg": "SG", "singapore": "SG",
}

def fetch_json(url, timeout=8):
    req = urllib.request.Request(url, headers={"User-Agent": "muse-country-check"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.load(resp)


def check_ip_api(ip):
    """Returns a result dict or None if the source failed."""
    try:
        url = ("http://ip-api.com/json/" + ip +
               "?fields=status,query,country,countryCode,city,isp,org,proxy,hosting")
        data = fetch_json(url)
        if data.get("status") != "success" or not data.get("countryCode"):
            return None
        flagged = bool(data.get("proxy") or data.get("hosting"))
        kind = "proxy/VPN" if data.get("proxy") else ("datacenter/hosting" if data.get("hosting") else "clean")
        return {
            "source": "ip-api.com",
            "ip": data.get("query") or ip,
            "code": data["countryCode"].upper(),
            "country": data.get("country") or "",
            "city": data.get("city") or "",
            "provider": data.get("org") or data.get("isp") or "",
            "flagged": flagged,
            "kind": kind,
        }
    except Exception:
        return None


def check_proxycheck(ip):
    """Returns a result dict or None if the source failed or has no IP to check."""
    if not ip:
        return None
    try:
        data = fetch_json("https://proxycheck.io/v2/" + ip + "?vpn=1&asn=1")
        info = data.get(ip)
        if data.get("status") != "ok" or not isinstance(info, dict):
            return None
        flagged = (info.get("proxy") == "yes")
        return {
            "source": "proxycheck.io",
            "ip": ip,
            "code": (info.get("isocode") or "").upper(),
            "country": info.get("country") or "",
            "city": info.get("city") or "",
            "provider": info.get("organisation") or info.get("provider") or "",
            "flagged": flagged,
            "kind": (info.get("type") or ("proxy/VPN" if flagged else "clean")),
        }
    except Exception:
        return None


def lookup(ip=""):
    """Collect results from both sources. Returns (results, checked_ip)."""
    first = check_ip_api(ip)
    checked_ip = ip or (first["ip"] if first else "")
    results = [r for r in (first, check_proxycheck(checked_ip)) if r]
    return results, checked_ip


def verdict(results):
    main = results[0]
    label = main["country"] or SUPPORTED.get(main["code"], main["code"])
    place = f"{main['city']}, {label}" if main["city"] else label
    flags = [r["flagged"] for r in results]
    conn = "VPN/datacenter" if any(flags) else "residential"
    print(f"IP: {main['ip']} - {place} ({conn})")

    country_yes = main["code"] in SUPPORTED
    print(f"Muse in this country: {'YES' if country_yes else 'NO'}")
    if country_yes and not any(flags):
        print("Start on this connection: YES")
    elif country_yes:
        print("Start on this connection: NO - use a home connection, not a VPN")
    else:
        print("Start on this connection: NO")
    print("Creator: @iMoh4mm4D")


def verdict_by_name(code):
    if code in SUPPORTED:
        print(f"{SUPPORTED[code]}: YES")
    else:
        print("NO - not available there (only US, Canada, Japan, Singapore)")
    print("Creator: @iMoh4mm4D")


def main():
    ip = sys.argv[1].strip() if len(sys.argv) > 1 else ""
    results, checked_ip = lookup(ip)
    if results:
        verdict(results)
        return
    print("Auto-detection failed. Type a country name or code (e.g. Iran or IR):")
    try:
        q = input("> ").strip()
    except EOFError:
        q = ""
    if not q:
        return
    code = ALIASES.get(q.lower()) or (q.upper() if len(q) == 2 else None)
    if code:
        verdict_by_name(code)
    else:
        # Any country other than the four supported ones is not available yet.
        print(f"{q}: NO - not available there (only US, Canada, Japan, Singapore)")
        print("Creator: @iMoh4mm4D")


if __name__ == "__main__":
    main()
