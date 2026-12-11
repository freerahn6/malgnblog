"""blog.malgnsoft.com Search Console 조회 도구 (조회 전용).

인증: OAuth 사용자 승인(tantan@malgnsoft.com) — 토큰은 저장소 밖에 둔다.
  클라이언트  C:/Users/tantan/.secrets/gsc-malgnblog-oauth-client.json
  토큰        C:/Users/tantan/.secrets/gsc-malgnblog-token.json  (만료 시 자동 갱신·재저장)

사용:
  python gsc.py sites                         접근 가능한 속성
  python gsc.py sitemaps                      제출된 사이트맵 상태
  python gsc.py perf [일수=90] [차원=query]    실적(query|page|date|device|country)
  python gsc.py inspect [URL ...]             URL 검사(색인 여부·사유). 생략 시 사이트맵 전체
날짜: Search Console 실적 날짜는 Google 기준(태평양시) 일자다. 범위 계산은 서울 날짜로 한다.
"""
import json, sys, urllib.parse, urllib.request, re
from datetime import datetime, timedelta, timezone
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request, AuthorizedSession

SITE = "https://blog.malgnsoft.com/"
TOKEN = "C:/Users/tantan/.secrets/gsc-malgnblog-token.json"
API = "https://searchconsole.googleapis.com"
KST = timezone(timedelta(hours=9))


def session():
    creds = Credentials.from_authorized_user_file(TOKEN)
    if not creds.valid:
        creds.refresh(Request())
        open(TOKEN, "w", encoding="utf-8").write(creds.to_json())
    return AuthorizedSession(creds)


def site_path():
    return urllib.parse.quote(SITE, safe="")


def cmd_sites(s, _):
    print(json.dumps(s.get(f"{API}/webmasters/v3/sites").json(), ensure_ascii=False, indent=1))


def cmd_sitemaps(s, _):
    r = s.get(f"{API}/webmasters/v3/sites/{site_path()}/sitemaps").json()
    for m in r.get("sitemap", []):
        c = m.get("contents", [{}])[0]
        print(m["path"], "| 제출", m.get("lastSubmitted"), "| 읽음", m.get("lastDownloaded"),
              "| 오류", m.get("errors"), "경고", m.get("warnings"),
              "| 제출URL", c.get("submitted"), "색인", c.get("indexed"))
    if not r.get("sitemap"):
        print("제출된 사이트맵 없음", r)


def cmd_perf(s, args):
    days = int(args[0]) if args else 90
    dim = args[1] if len(args) > 1 else "query"
    end = datetime.now(KST).date()
    start = end - timedelta(days=days)
    body = {"startDate": str(start), "endDate": str(end), "dimensions": [dim], "rowLimit": 1000}
    r = s.post(f"{API}/webmasters/v3/sites/{site_path()}/searchAnalytics/query", json=body).json()
    rows = r.get("rows", [])
    print(f"{start} ~ {end} | 차원 {dim} | {len(rows)}행")
    for x in sorted(rows, key=lambda x: -x["impressions"]):
        print(f'{x["keys"][0]}\t노출 {x["impressions"]}\t클릭 {x["clicks"]}\tCTR {x["ctr"]:.1%}\t순위 {x["position"]:.1f}')
    if "error" in r:
        print(r["error"])


def sitemap_urls():
    xml = urllib.request.urlopen(SITE + "sitemap.xml", timeout=20).read().decode("utf-8")
    return re.findall(r"<loc>(.*?)</loc>", xml)


def cmd_inspect(s, args):
    urls = args or sitemap_urls()
    tally = {}
    for u in urls:
        r = s.post(f"{API}/v1/urlInspection/index:inspect",
                   json={"inspectionUrl": u, "siteUrl": SITE, "languageCode": "ko"}).json()
        ir = r.get("inspectionResult", {}).get("indexStatusResult", {})
        state = ir.get("coverageState") or r.get("error", {}).get("message")
        tally[state] = tally.get(state, 0) + 1
        print(f'{u}\t{ir.get("verdict")}\t{state}\t크롤 {ir.get("lastCrawlTime","-")}\t'
              f'robots {ir.get("robotsTxtState")}\t색인허용 {ir.get("indexingState")}\t'
              f'canonical(구글) {ir.get("googleCanonical","-")}')
    print("\n== 집계 ==")
    for k, v in sorted(tally.items(), key=lambda kv: -kv[1]):
        print(v, k)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cmd, rest = (sys.argv[1], sys.argv[2:]) if len(sys.argv) > 1 else ("sites", [])
    globals()[f"cmd_{cmd}"](session(), rest)
