# Crunchbase Scraper API

Scrape Crunchbase with a JSON API. This repo has working Python examples for DataGuru's Crunchbase scraper APIs: Crunchbase Organization Details and Crunchbase Organization Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Crunchbase APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Crunchbase Organization Details](#crunchbase-organization-details) | Get a company's Crunchbase profile from its Crunchbase organization URL, including description, website, headquarters, industries, employee range, rank, founders, key people, funding rounds, investors, investments, acquisitions, similar companies, news and contact links. | $0.0022 | [https://dataguru.cc/apis/crunchbase-organization-details/](https://dataguru.cc/apis/crunchbase-organization-details/) |
| [Crunchbase Organization Search](#crunchbase-organization-search) | Search Crunchbase by company name or keyword and get matching organizations with their Crunchbase URLs, permalinks, short descriptions and logos. | $0.0012 | [https://dataguru.cc/apis/crunchbase-organization-search/](https://dataguru.cc/apis/crunchbase-organization-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/crunchbase-scraper-api.git
cd crunchbase-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py crunchbase-organization-details
```

## Examples

Every example covers all 2 Crunchbase APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O crunchbase.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Crunchbase Organization Details

Get a company's Crunchbase profile from its Crunchbase organization URL, including description, website, headquarters, industries, employee range, rank, founders, key people, funding rounds, investors, investments, acquisitions, similar companies, news and contact links.

- Endpoint: `POST https://api.dataguru.cc/api/v1/crunchbase/organizations/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/crunchbase-organization-details/
- Documentation: https://dataguru.cc/documentation/crunchbase-organization-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `organization_url` | string | yes | Full Crunchbase organization URL (e.g. https://www.crunchbase.com/organization/stripe). |

**Response fields:** `permalink`, `uuid`, `name`, `legal_name`, `url`, `short_description`, `description`, `website`, `logo`, `operating_status`, `ipo_status`, `employee_count`, `last_funding_type`, `headquarters`, `location_groups`, `industries`, `industry_groups`, `tags`, `hubs`, `rank`, `contact`, `social_links`, `founders`, `counts`, `funding_rounds`, `investors`, `investments`, `acquisitions`, `sub_organizations`, `exits`, `key_people`, `board_and_advisors`, `similar_companies`, `products`, `technology`, `news`, `awards`, `partnerships`, `product_launches`, `key_employee_changes`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/crunchbase/organizations/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"organization_url": "https://www.crunchbase.com/organization/stripe"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "permalink": "https://example.com/...",
  "uuid": "1234567890",
  "name": "string",
  "legal_name": "string",
  "url": "https://example.com/...",
  "short_description": "string",
  "description": "string",
  "website": "string",
  "logo": "string",
  "operating_status": "string",
  "ipo_status": "string",
  "employee_count": "string",
  "last_funding_type": "string",
  "headquarters": {
    "city": "string",
    "region": "string",
    "country": "string",
    "continent": "string",
    "full": "string"
  },
  "location_groups": [
    "string"
  ],
  "industries": [
    "string"
  ],
  "industry_groups": [
    "string"
  ],
  "tags": [
    "string"
  ],
  "hubs": [
    "string"
  ],
  "rank": {
    "crunchbase_rank": 0,
    "company_rank": 0,
    "rank_change_90d": 0.0
  },
  "contact": {
    "email": "user@example.com",
    "phone": "string"
  },
  "social_links": {
    "linkedin": "string",
    "twitter": "string",
    "facebook": "string"
  },
  "founders": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string"
    }
  ],
  "counts": {
    "funding_rounds": 0,
    "investors": 0,
    "lead_investors": 0,
    "investments": 0,
    "lead_investments": 0,
    "acquisitions": 0,
    "sub_organizations": 0,
    "current_employee_profiles": 0,
    "board_and_advisors": 0,
    "contacts": 0
  },
  "funding_rounds": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "investment_type": "string",
      "num_investors": 0,
      "lead_investors": [
        {
          "name": "string",
          "permalink": "https://example.com/...",
          "url": "https://example.com/...",
          "image": "string"
        }
      ]
    }
  ],
  "investors": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "is_lead_investor": false,
      "funding_round": "string"
    }
  ],
  "investments": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "funding_round": "string"
    }
  ],
  "acquisitions": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string"
    }
  ],
  "sub_organizations": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "ownership_type": "string"
    }
  ],
  "exits": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "short_description": "string"
    }
  ],
  "key_people": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "title": "string",
      "started_on": "string"
    }
  ],
  "board_and_advisors": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string",
      "role": "string"
    }
  ],
  "similar_companies": [
    {
      "name": "string",
      "permalink": "https://example.com/...",
      "url": "https://example.com/...",
      "image": "string"
    }
  ],
  "products": [
    {
      "name": "string",
      "description": "string"
    }
  ],
  "technology": {
    "monthly_website_visits": 0.0,
    "website_visits_change_pct": 0.0,
    "app_downloads": 0.0,
    "num_technologies_used": 0,
    "num_software_products_used": 0,
    "technologies": [
      {
        "name": "string",
        "categories": [
          "string"
        ]
      }
    ],
    "software_used": [
      "string"
    ]
  },
  "news": [
    {
      "title": "string",
      "publisher": "string",
      "author": "string",
      "url": "https://example.com/...",
      "date": "2026-01-01T12:00:00Z"
    }
  ],
  "awards": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "partnerships": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "product_launches": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "key_employee_changes": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "layoffs": [
    {
      "title": "string",
      "description": "string",
      "date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "offices": [
    {
      "description": "string",
      "opening_date": "2026-01-01T12:00:00Z",
      "press_references": [
        {
          "title": "string",
          "publisher": "string",
          "url": "https://example.com/...",
          "posted_on": "string"
        }
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Crunchbase Organization Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Crunchbase Organization Search

Search Crunchbase by company name or keyword and get matching organizations with their Crunchbase URLs, permalinks, short descriptions and logos.

- Endpoint: `POST https://api.dataguru.cc/api/v1/crunchbase/organizations/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/crunchbase-organization-search/
- Documentation: https://dataguru.cc/documentation/crunchbase-organization-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of organizations to return (1-25). Default: `10`. |
| `query` | string | yes | Company name or keywords, e.g. "stripe" |

**Response fields:** `query`, `total_matches`, `results_count`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/crunchbase/organizations/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "stripe"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "total_matches": 0,
  "results_count": 0,
  "results": [
    {
      "position": 0,
      "name": "string",
      "permalink": "https://example.com/...",
      "uuid": "1234567890",
      "url": "https://example.com/...",
      "short_description": "string",
      "logo": "string",
      "data_facets": [
        "string"
      ]
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Crunchbase Organization Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
