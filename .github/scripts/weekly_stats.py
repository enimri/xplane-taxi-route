#!/usr/bin/env python3
"""The weekly Taxi Route summary for Discord.

Downloads of the GitHub releases (total, the newest version by platform, the
change since the last summary, kept in the --state file), bug reports opened and
closed in that time and still open, and, with USAGE_URL set, the opt-in usage
counter.

The webhook comes from the DISCORD_WEBHOOK environment variable and is never
printed. Without it, or with --dry-run, the message is only printed.
"""
import argparse
import datetime
import json
import os
import re
import sys
import urllib.error
import urllib.request

UA = "TaxiRouteCI (https://github.com/enimri/xplane-taxi-route, 1.0)"
BLUE = 0x3498DB


def github(path):
    req = urllib.request.Request("https://api.github.com/" + path, headers={"User-Agent": UA, "Accept": "application/vnd.github+json"})
    token = os.environ.get("GH_TOKEN")
    if token:
        req.add_header("Authorization", "Bearer " + token)
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def iso(d):
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_time(s):
    return datetime.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def issues(repo, state, since=None):
    """Issues (not pull requests) of the public repository, newest first."""
    q = f"repos/{repo}/issues?state={state}&per_page=100&sort=created"
    if since:
        q += "&since=" + iso(since)  # updated since
    return [i for i in github(q) if "pull_request" not in i]


def issue_line(i):
    title = i["title"] if len(i["title"]) <= 80 else i["title"][:77] + "..."
    return f"- [#{i['number']}]({i['html_url']}) {title}"


def usage(url):
    """{'users_7d': n, 'users_30d': n, 'versions': {...}} from the usage counter, or None."""
    if not url:
        return None
    try:
        req = urllib.request.Request(url.rstrip("/") + "/stats", headers={"User-Agent": UA})
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except Exception as e:  # the summary goes out without it
        print(f"usage counter not reachable: {type(e).__name__}", file=sys.stderr)
        return None


def platform(name):
    n = name.lower()
    if "windows" in n:
        return "Windows"
    if "macos" in n:
        return "macOS"
    if "linux" in n:
        return "Linux"
    if "all-platforms" in n:
        return "Zip (all platforms)"
    return name


def stats_message(releases, last, new=(), closed=(), open_=(), use=None):
    releases = [r for r in releases if not r.get("draft")]
    counts = {}
    for r in releases:
        for a in r.get("assets", []):
            counts[r["tag_name"] + "/" + a["name"]] = a.get("download_count", 0)
    total = sum(counts.values())
    lines = [f"**Total downloads:** {total:,}"]
    if last and "total" in last:
        lines[0] += f"  (+{total - last['total']:,} since {last.get('date', 'last time')})"
    if use:
        lines.append(f"**Users (opt-in counter):** {use.get('users_7d', 0):,} in the last 7 days, "
                     f"{use.get('users_30d', 0):,} in 30 days")
        vers = use.get("versions") or {}
        if vers:
            lines.append("By version (7 days): " + ", ".join(f"v{v}: {n:,}" for v, n in sorted(vers.items(), key=lambda kv: -kv[1])[:6]))
    if releases:
        newest = releases[0]  # the API lists the newest first
        per = {}
        for a in newest.get("assets", []):
            per[platform(a["name"])] = per.get(platform(a["name"]), 0) + a.get("download_count", 0)
        lines.append(f"\n**{newest['tag_name']}** (newest): {sum(per.values()):,}")
        lines += [f"- {k}: {v:,}" for k, v in sorted(per.items(), key=lambda kv: -kv[1])]
        older = [(r["tag_name"], sum(a.get("download_count", 0) for a in r.get("assets", []))) for r in releases[1:6]]
        if older:
            lines.append("\n**Before that:** " + ", ".join(f"{t}: {n:,}" for t, n in older))
    lines.append(f"\n**Bug reports:** {len(new)} new, {len(closed)} closed, {len(open_)} open")
    lines += [issue_line(i) for i in list(new)[:8]]
    if len(new) > 8:
        lines.append(f"...and {len(new) - 8} more")
    lines.append("\n*Downloads count the release page only: updates from inside X-Plane or by Skunkcrafts Updater are not "
                 "included." + (" The users counter only counts pilots who switched it on." if use else "") + "*")
    desc = "\n".join(lines)
    if len(desc) > 4000:
        desc = desc[:4000].rsplit("\n", 1)[0]
    msg = {"embeds": [{"title": "Taxi Route this week", "description": desc, "color": BLUE}]}
    state = {"total": total, "date": datetime.date.today().isoformat(), "assets": counts}
    return msg, state


def post(msg, dry):
    hook = os.environ.get("DISCORD_WEBHOOK", "").strip()
    if dry or not hook:
        if not hook and not dry:
            print("DISCORD_WEBHOOK is not set: not posting. The message would be:")
        print(json.dumps(msg, indent=2, ensure_ascii=False))
        return 0
    if not re.match(r"https://(discord|discordapp)\.com/api/webhooks/", hook):
        print("DISCORD_WEBHOOK does not look like a Discord webhook address; not posting.", file=sys.stderr)
        return 1
    body = json.dumps({"username": "Taxi Route", "allowed_mentions": {"parse": []}, **msg}).encode()
    req = urllib.request.Request(hook, data=body, headers={"Content-Type": "application/json", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"Posted to Discord ({r.status}).")
            return 0
    except urllib.error.HTTPError as e:
        print(f"Discord refused the message: HTTP {e.code} {e.read()[:300]!r}", file=sys.stderr)
        return 1


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "enimri/xplane-taxi-route"))
    p.add_argument("--state", default="stats/downloads.json")
    p.add_argument("--dry-run", action="store_true")
    a = p.parse_args()
    try:
        last = json.load(open(a.state, encoding="utf-8"))
    except (OSError, ValueError):
        last = None
    now = datetime.datetime.utcnow()
    since = now - datetime.timedelta(days=7)
    if last and last.get("date"):
        since = min(since, datetime.datetime.strptime(last["date"], "%Y-%m-%d"))
    recent = issues(a.repo, "all", since)
    new = [i for i in recent if parse_time(i["created_at"]) >= since]
    closed = [i for i in recent if i.get("closed_at") and parse_time(i["closed_at"]) >= since]
    msg, state = stats_message(github(f"repos/{a.repo}/releases?per_page=100"), last, new, closed,
                               issues(a.repo, "open"), usage(os.environ.get("USAGE_URL", "")))
    rc = post(msg, a.dry_run)
    if rc == 0 and not a.dry_run:
        os.makedirs(os.path.dirname(a.state) or ".", exist_ok=True)
        with open(a.state, "w", encoding="utf-8", newline="\n") as f:
            json.dump(state, f, indent=1)
            f.write("\n")
    return rc


if __name__ == "__main__":
    sys.exit(main())
