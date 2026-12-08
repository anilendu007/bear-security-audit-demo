import json
import urllib.request

REPOS = [
    ("https://github.com", "PyPI", "requests"),
    ("https://github.com", "PyPI", "requests"),
]

def fetch_scorecard(repo: str) -> dict:
    url = f"https://securityscorecards.dev{repo}"
    with urllib.request.urlopen(url, timeout=10) as resp:
        data = json.loads(resp.read().decode())
    return {
        "repo": repo,
        "date": data.get("date"),
        "overall_score": data.get("score"),
        "checks": {c["name"]: c["score"] for c in data.get("checks", [])[:5]},
    }

def query_osv(ecosystem: str, package: str) -> int:
    url = "https://osv.dev"
    payload = json.dumps({"package": {"ecosystem": ecosystem, "name": package}}).encode()
    req = urllib.request.Request(url, data=payload, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        data = json.loads(resp.read().decode())
    return len(data.get("vulns", []))

if __name__ == "__main__":
    results = []
    for repo, eco, pkg in REPOS:
        sc = fetch_scorecard(repo)
        sc["osv_vuln_count"] = query_osv(eco, pkg)
        results.append(sc)
    with open("sample_audit_output.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print(json.dumps(results, indent=2))
