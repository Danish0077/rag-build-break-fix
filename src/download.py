"""Pull a few 10-K filings from SEC EDGAR into data/.

Multiple companies on purpose: it lets us reproduce 'wrong company / wrong year'
retrieval errors later. SEC rejects requests without a contact User-Agent.
"""

import time
from pathlib import Path

import requests

# Put your real name + email here before running, or SEC will block you.
HEADERS = {"User-Agent": "Meraki Work Trial youremail@example.com"}
DATA_DIR = Path("data")
TICKERS = ["AAPL", "MSFT", "NVDA"]


def cik_for(ticker: str) -> str:
    tickers = requests.get(
        "https://www.sec.gov/files/company_tickers.json", headers=HEADERS, timeout=30
    ).json()
    for row in tickers.values():
        if row["ticker"].upper() == ticker.upper():
            return str(row["cik_str"]).zfill(10)  # CIK must be 10 digits
    raise ValueError(f"{ticker} not found in SEC ticker list")


def download_10k(ticker: str, limit: int = 1) -> None:
    cik = cik_for(ticker)
    recent = requests.get(
        f"https://data.sec.gov/submissions/CIK{cik}.json", headers=HEADERS, timeout=30
    ).json()["filings"]["recent"]

    saved = 0
    for form, accession, primary_doc in zip(
        recent["form"], recent["accessionNumber"], recent["primaryDocument"]
    ):
        if form != "10-K":
            continue

        accession_nodash = accession.replace("-", "")
        url = f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{accession_nodash}/{primary_doc}"
        html = requests.get(url, headers=HEADERS, timeout=60).text

        DATA_DIR.mkdir(exist_ok=True)
        out_path = DATA_DIR / f"{ticker}_{accession}.html"
        out_path.write_text(html, encoding="utf-8")
        print(f"saved {out_path}")

        saved += 1
        time.sleep(0.5)  # don't hammer SEC
        if saved >= limit:
            return


if __name__ == "__main__":
    for ticker in TICKERS:
        download_10k(ticker)
