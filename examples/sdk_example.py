"""Crunchbase scraper API: DataGuru Python SDK example.

Runs DataGuru's Crunchbase APIs and prints the JSON they return:
  - Crunchbase Organization Details: $0.0022 per successful request ($2.20 per 1,000)
  - Crunchbase Organization Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py crunchbase-organization-details
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def crunchbase_organization_details(dg):
    """Crunchbase Organization Details: Get a company's Crunchbase profile from its Crunchbase organization URL, including description, website, headquarters, industries, employee range, rank, founders, key people, funding rounds, investors, investments, acquisitions, similar companies, news and contact links."""
    return dg.call(
        "crunchbase-organization-details",
        organization_url="https://www.crunchbase.com/organization/stripe",
    )


def crunchbase_organization_search(dg):
    """Crunchbase Organization Search: Search Crunchbase by company name or keyword and get matching organizations with their Crunchbase URLs, permalinks, short descriptions and logos."""
    return dg.call(
        "crunchbase-organization-search",
        query="stripe",
    )


EXAMPLES = {
    "crunchbase-organization-details": crunchbase_organization_details,
    "crunchbase-organization-search": crunchbase_organization_search,
}
DEFAULT = ['crunchbase-organization-details', 'crunchbase-organization-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
