import json, os, urllib.request
from pathlib import Path

USER = "r-akib-77"
COLORS = {"NONE": "#164E63", "FIRST_QUARTILE": "#0E7490", "SECOND_QUARTILE": "#0891B2",
          "THIRD_QUARTILE": "#06B6D4", "FOURTH_QUARTILE": "#22D3EE"}
QUERY = """query($u:String!){ user(login:$u){
  contributionsCollection{ contributionCalendar{ totalContributions
    weeks{ contributionDays{ contributionLevel weekday } } } }
  repositories(first:100, ownerAffiliations:OWNER, privacy:PUBLIC){ totalCount
    nodes{ isFork languages(first:20){ edges{ size node{ name } } } } } } }"""


def api(url, body=None):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
        headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"], "User-Agent": USER})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    if data.get("errors"):
        raise SystemExit(data["errors"])
    return data


def text(x, y, value, size=14, fill="#F8FAFC", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{value}</text>'


def box(x, w):
    return f'<rect x="{x}" y="25" width="{w}" height="380" rx="14" fill="#0F172A" stroke="#164E63" stroke-width="2"/>'


def render(commits, repos, total, weeks, langs):
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="430" viewBox="0 0 1000 430" '
         'font-family="JetBrains Mono, Fira Code, monospace">',
         '<rect width="1000" height="430" rx="18" fill="#020617"/>', box(25, 590), box(635, 340),
         text(55, 66, "GITHUB STATS", 22, "#38BDF8", 'font-weight="700"'),
         text(55, 105, f"github.com/{USER}", 13, "#64748B"),
         text(665, 66, "TOP LANGUAGES", 20, "#38BDF8", 'font-weight="700"'),
         text(665, 105, "public repos, by bytes", 13, "#64748B")]
    for x, label, value in ((55, "PUBLIC COMMITS", commits), (230, "REPOSITORIES", repos),
                            (410, "LAST 12 MONTHS", total)):
        o += [text(x, 165, label, 14, "#CBD5E1"), text(x, 195, f"{value:,}", 26, extra='font-weight="700"')]
    o.append(text(55, 245, "CONTRIBUTION ACTIVITY", 14, "#CBD5E1"))
    for i, week in enumerate(weeks[-31:]):
        for d in week["contributionDays"]:
            o.append(f'<rect x="{55 + i * 17}" y="{262 + d["weekday"] * 17}" width="13" height="13" '
                     f'rx="3" fill="{COLORS[d["contributionLevel"]]}"/>')
    everything = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:4]
    for i, (name, size) in enumerate(top):
        y, share = 160 + i * 55, size / everything
        o += [text(665, y, name), text(945, y, f"{share:.1%}", fill="#38BDF8", extra='text-anchor="end"'),
              f'<rect x="665" y="{y + 12}" width="280" height="8" rx="4" fill="#164E63"/>',
              f'<rect x="665" y="{y + 12}" width="{280 * share:.0f}" height="8" rx="4" fill="#38BDF8"/>']
    other = 1 - sum(s for _, s in top) / everything
    o += [text(665, 385, "Other", 12, "#64748B"),
          text(945, 385, f"{other:.1%}", 12, "#64748B", 'text-anchor="end"'), "</svg>"]
    return "\n".join(o)


def main():
    user = api("https://api.github.com/graphql", {"query": QUERY, "variables": {"u": USER}})["data"]["user"]
    commits = api(f"https://api.github.com/search/commits?q=author:{USER}&per_page=1")["total_count"]
    langs = {}
    for repo in user["repositories"]["nodes"]:
        if not repo["isFork"]:
            for e in repo["languages"]["edges"]:
                langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    Path("assets/github-stats.svg").write_text(
        render(commits, user["repositories"]["totalCount"], cal["totalContributions"], cal["weeks"], langs),
        encoding="utf-8")


if __name__ == "__main__":
    main()