"""Build monthly retail sales for Great Britain from the ONS Retail Sales Index time series file (DRSI).

One download holds every series the Office for National Statistics publishes for the index. This keeps the
seasonally adjusted volume and value of sales by kind of shop, and the share of sales made online.
Writes data/retail-sales.csv and data/online-sales.csv.
Standard library only. Run: python3 scripts/build.py   (or pass a saved drsi.csv as the first argument)
"""
import csv
import io
import re
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
URL = ("https://www.ons.gov.uk/file?uri=/businessindustryandtrade/retailindustry/datasets/retailsales/"
       "current/drsi.csv")
HEADERS = {"User-Agent": "DataHub (+https://datahub.io)"}
BASE_YEAR = "2024"
MONTHS = {m: i for i, m in enumerate("JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split(), 1)}

# sector: (volume series, value series, first month, words that must be in both ONS titles)
SALES = {
    "All retailing": ("J5EK", "J5C4", "1996-01", "All Retailers inc fuel"),
    "All retailing excluding fuel": ("J467", "J468", "1988-01", "All Retailers ex fuel"),
    "Food stores": ("EAPT", "EAQW", "1988-01", "Predominantly food stores"),
    "Non-food stores": ("EAPV", "EAQY", "1988-01", "Predominantly non-food stores"),
    "Department stores": ("EAPU", "EAQX", "1988-01", "Non-Specialised"),
    "Clothing and footwear stores": ("EAPX", "EARA", "1988-01", "Textile"),
    "Household goods stores": ("EAPY", "EARB", "1988-01", "Household goods"),
    "Other non-food stores": ("EAPW", "EAQZ", "1988-01", "Other non-food"),
    "Non-store retailing": ("J5DZ", "J5BI", "1988-01", "Non-store Retailing"),
    "Automotive fuel": ("JO5A", "JO2G", "1996-01", "Automotive fuel"),
}
# sector: (online share adjusted, online share unadjusted, online spending per week in GBP million)
ONLINE = {
    "All retailing excluding fuel": ("MS6Y", "J4MC", "MZX6"),
    "Food stores": ("MS72", "KQ77", "MZX7"),
    "Non-food stores": ("MS73", "KQ78", "MZX8"),
    "Department stores": ("MS6Z", "KQ76", "MZX9"),
    "Clothing and footwear stores": ("MS76", "KQ7B", "MZXV"),
    "Household goods stores": ("MS77", "KQ7C", "MZY2"),
    "Other non-food stores": ("MS74", "KQ79", "MZY3"),
    "Non-store retailing": ("MS75", "KQ7A", "MZY4"),
}


def fetch():
    if len(sys.argv) > 1:
        return Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    for attempt in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(URL, headers=HEADERS), timeout=180) as r:
                return r.read().decode("utf-8-sig")
        except OSError:
            if attempt == 3:
                raise
            time.sleep(20 * (attempt + 1))


def month(text):
    m = re.fullmatch(r"(\d{4}) ([A-Z]{3})", text)
    return f"{m[1]}-{MONTHS[m[2]]:02d}" if m else None


def number(text):
    assert re.fullmatch(r"\d+(\.\d+)?", text), text
    return f"{float(text):.1f}"


def main():
    rows = list(csv.reader(io.StringIO(fetch())))
    head = {r[0]: r for r in rows[:7]}
    assert list(head)[:5] == ["Title", "CDID", "PreUnit", "Unit", "Release Date"], list(head)
    column = {code: i for i, code in enumerate(head["CDID"])}
    title = {code: head["Title"][i] for code, i in column.items()}
    monthly = {month(r[0]): r for r in rows[7:] if month(r[0])}
    annual = {r[0]: r for r in rows[7:] if re.fullmatch(r"\d{4}", r[0])}
    months = sorted(monthly)
    first, last = months[0], months[-1]
    span = (int(last[:4]) - int(first[:4])) * 12 + int(last[5:]) - int(first[5:]) + 1
    assert first == "1988-01", first
    assert span == len(months) and last >= "2026-11", "gap in the months, or an old file"

    def series(code, start):
        """Month -> value text; no gaps allowed from `start` to the latest month."""
        found = {m: number(monthly[m][column[code]]) for m in months if monthly[m][column[code]]}
        assert min(found) == start, (code, title[code], min(found))
        assert list(found) == [m for m in months if m >= start], (code, "gap")
        return found

    sales = []
    for sector, (volume, value, start, words) in SALES.items():
        for code, kind in ((volume, "vol"), (value, "val")):
            t = title[code].lower()
            assert words.lower() in t and kind in t, (code, title[code])
            assert ("seasonally adjusted" in t or "sa)" in t) and "not seas" not in t and "nsa" not in t, (code, t)
            assert annual[BASE_YEAR][column[code]] == "100.0", \
                f"{code}: ONS has changed the base year; update the descriptions, README and charts"
        vol, val = series(volume, start), series(value, start)
        sales += [[f"{m}-01", sector, vol[m], val[m]] for m in vol]

    online = []
    for sector, (adjusted, unadjusted, pounds) in ONLINE.items():
        assert "proportion of retail" in title[adjusted] and ": SA:" in title[adjusted], title[adjusted]
        assert "proportion of retail" in title[unadjusted] or "percentage of total retail" in title[unadjusted]
        assert "Average Weekly Sales £million" in title[pounds] and "Val SA" in title[pounds], title[pounds]
        a, p = series(adjusted, "2008-01"), series(pounds, "2008-01")
        u = series(unadjusted, "2006-11" if unadjusted == "J4MC" else "2009-01")
        for m in sorted(a.keys() | u.keys()):
            assert all(0 < float(s[m]) < 100 for s in (a, u) if m in s), (sector, m)
            online.append([f"{m}-01", sector, a.get(m, ""), u.get(m, ""), p.get(m, "")])

    for table in (sales, online):
        assert len({(r[0], r[1]) for r in table}) == len(table), "duplicate rows"
    # Online spending in the parts must not exceed the whole
    week = {(r[0], r[1]): float(r[4]) for r in online if r[4]}
    for d in {k[0] for k in week}:
        parts = sum(week[(d, s)] for s in ("Food stores", "Non-food stores", "Non-store retailing"))
        assert abs(parts - week[(d, "All retailing excluding fuel")]) < 1, (d, parts)
    assert len(sales) >= 4478 and len(online) >= 1830, (len(sales), len(online))

    for name, header, table in (
            ("retail-sales", ["date", "sector", "volume_index", "value_index"], sales),
            ("online-sales", ["date", "sector", "online_share", "online_share_unadjusted",
                              "online_spending_gbp_million_per_week"], online)):
        with open(ROOT / "data" / f"{name}.csv", "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(header)
            w.writerows(table)
    print(f"ONS release {head['Release Date'][column['J5EK']]}: to {last}; {len(sales)} sales rows, {len(online)} online rows")


if __name__ == "__main__":
    main()
