# Crunchbase Scraper API

Scrape Crunchbase with a JSON API. This repo has working Python examples for DataGuru's Crunchbase scraper APIs: Crunchbase Organization Details and Crunchbase Organization Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0033 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Crunchbase APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Crunchbase Organization Details](#crunchbase-organization-details) | Get a company's Crunchbase profile from its Crunchbase organization URL, including description, website, headquarters, industries, employee range, rank, founders, key people, funding rounds, investors, investments, acquisitions, similar companies, news and contact links. | $0.0033 | [https://dataguru.cc/apis/crunchbase-organization-details/](https://dataguru.cc/apis/crunchbase-organization-details/) |
| [Crunchbase Organization Search](#crunchbase-organization-search) | Search Crunchbase by company name or keyword and get matching organizations with their Crunchbase URLs, permalinks, short descriptions and logos. | $0.0033 | [https://dataguru.cc/apis/crunchbase-organization-search/](https://dataguru.cc/apis/crunchbase-organization-search/) |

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
- Price: $0.0033 per successful request ($3.30 per 1,000)
- Rate limit: 100 requests/minute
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
  "permalink": "stripe",
  "uuid": "6f83ddd7-d637-61f8-06b2-438a0037605f",
  "name": "Stripe",
  "legal_name": "Stripe, LLC",
  "url": "https://www.crunchbase.com/organization/stripe",
  "short_description": "Stripe provides financial infrastructure that supports online and in-person payments, billing, money movement, and financial services.",
  "description": "Stripe provides financial infrastructure and software that supports online and in-person payments, billing, money movement, and financial services. Its products include Payments, Checkout, Billing, Invoicing, Connect, Issuing, Treasury, Tax, Radar, and Stripe Terminal, serving businesses with different payment and revenue models. The company also provides tools for subscriptions, fraud…",
  "website": "https://stripe.com",
  "logo": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/82700c1a09d149ef87c707c065d73317",
  "operating_status": "active",
  "ipo_status": "private",
  "employee_count": "5001-10000",
  "last_funding_type": "secondary market",
  "headquarters": {
    "city": "South San Francisco",
    "region": "California",
    "country": "United States",
    "continent": "North America",
    "full": "South San Francisco, California, United States"
  },
  "location_groups": [
    "San Francisco Bay Area",
    "West Coast",
    "Western US"
  ],
  "industries": [
    "Billing",
    "Finance",
    "Financial Services",
    "FinTech",
    "Payments"
  ],
  "industry_groups": [
    "Financial Services",
    "Payments",
    "Software"
  ],
  "tags": [
    "unicorn"
  ],
  "hubs": [
    "Stripe Alumni Founded Companies",
    "Stripe Portfolio Companies"
  ],
  "rank": {
    "crunchbase_rank": 88,
    "company_rank": 59,
    "rank_change_90d": -0.9
  },
  "contact": {
    "email": "name@example.com",
    "phone": "+1 555-0100"
  },
  "social_links": {
    "linkedin": "https://www.linkedin.com/company/stripe",
    "twitter": "https://x.com/stripe",
    "facebook": "https://www.facebook.com/StripeHQ"
  },
  "founders": [
    {
      "name": "John Collison",
      "permalink": "john-collison",
      "url": "https://www.crunchbase.com/person/john-collison",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/a87f83359c974cecbcf5076584a73ebe"
    },
    {
      "name": "Patrick Collison",
      "permalink": "patrick-collison",
      "url": "https://www.crunchbase.com/person/patrick-collison",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/7cafa92abc644ad0865cc27d948f3c5d"
    }
  ],
  "counts": {
    "funding_rounds": 22,
    "investors": 77,
    "lead_investors": 18,
    "investments": 99,
    "lead_investments": 36,
    "acquisitions": 25,
    "sub_organizations": 8,
    "current_employee_profiles": 311,
    "board_and_advisors": 10,
    "contacts": 4732
  },
  "funding_rounds": [
    {
      "name": "Series I - Stripe",
      "permalink": "stripe-series-i--485aaa1e",
      "url": "https://www.crunchbase.com/funding_round/stripe-series-i--485aaa1e",
      "investment_type": "series_i",
      "num_investors": 15,
      "lead_investors": [
        {
          "name": "Andreessen Horowitz",
          "permalink": "andreessen-horowitz",
          "url": "https://www.crunchbase.com/organization/andreessen-horowitz",
          "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/a6eb3a1422d244bb940a52ea0fea7f36"
        },
        {
          "name": "Baillie Gifford",
          "permalink": "baillie-gifford",
          "url": "https://www.crunchbase.com/organization/baillie-gifford",
          "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/bk2oskacz4xl7j58b4bf"
        }
      ]
    },
    {
      "name": "Series H - Stripe",
      "permalink": "stripe-series-h--52ea4a6a",
      "url": "https://www.crunchbase.com/funding_round/stripe-series-h--52ea4a6a",
      "investment_type": "series_h",
      "num_investors": 11,
      "lead_investors": [
        {
          "name": "Allianz X",
          "permalink": "allianz-x",
          "url": "https://www.crunchbase.com/organization/allianz-x",
          "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/v1484563489/og57cceq9mabfpbo8k9t.png"
        },
        {
          "name": "AXA Group",
          "permalink": "axa",
          "url": "https://www.crunchbase.com/organization/axa",
          "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/v1488041872/ie8dvzqugkvxo0sleql6.png"
        }
      ]
    },
    {
      "name": "Series G - Stripe",
      "permalink": "stripe-series-g--4ec9d861",
      "url": "https://www.crunchbase.com/funding_round/stripe-series-g--4ec9d861",
      "investment_type": "series_g",
      "num_investors": 4,
      "lead_investors": [
        {
          "name": "Andreessen Horowitz",
          "permalink": "andreessen-horowitz",
          "url": "https://www.crunchbase.com/organization/andreessen-horowitz",
          "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/a6eb3a1422d244bb940a52ea0fea7f36"
        },
        {
          "name": "General Catalyst",
          "permalink": "general-catalyst-partners",
          "url": "https://www.crunchbase.com/organization/general-catalyst-partners",
          "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/2e14af31989642ea8b42e75137ed2dec"
        }
      ]
    }
  ],
  "investors": [
    {
      "name": "Robinhood Ventures",
      "permalink": "robinhood-ventures",
      "url": "https://www.crunchbase.com/organization/robinhood-ventures",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/180df7a11d614bdebe31b332f685135c",
      "is_lead_investor": true,
      "funding_round": "Secondary Market - Stripe"
    },
    {
      "name": "Alto",
      "permalink": "alto-special-situations-fund-scsp",
      "url": "https://www.crunchbase.com/organization/alto-special-situations-fund-scsp",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/b9da57a23bd74e0ba0d51f8756f02891",
      "is_lead_investor": false,
      "funding_round": "Secondary Market - Stripe"
    },
    {
      "name": "Andreessen Horowitz",
      "permalink": "andreessen-horowitz",
      "url": "https://www.crunchbase.com/organization/andreessen-horowitz",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/a6eb3a1422d244bb940a52ea0fea7f36",
      "is_lead_investor": false,
      "funding_round": "Secondary Market - Stripe"
    }
  ],
  "investments": [
    {
      "name": "Rocker",
      "permalink": "rocker-3c09",
      "url": "https://www.crunchbase.com/organization/rocker-3c09",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/d524898847db4d9faeda5c2b5a54a59e",
      "funding_round": "Seed Round - Rocker"
    },
    {
      "name": "Archive",
      "permalink": "archive-10bb",
      "url": "https://www.crunchbase.com/organization/archive-10bb",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/tgqwab7r749laekyuzf1",
      "funding_round": "Series A - Archive"
    },
    {
      "name": "Vox EPower",
      "permalink": "vox-epower",
      "url": "https://www.crunchbase.com/organization/vox-epower",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/945e8d66487a4efc9f452419582fb5da",
      "funding_round": "Non Equity Assistance - Vox EPower"
    }
  ],
  "acquisitions": [
    {
      "name": "ArchAstro",
      "permalink": "archastro",
      "url": "https://www.crunchbase.com/organization/archastro",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/7a2b56a76e784109b61335c1c23ff0e9"
    },
    {
      "name": "Parafin",
      "permalink": "parafin-1b48",
      "url": "https://www.crunchbase.com/organization/parafin-1b48",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/wdpeo0ywi5nbbujgkkji"
    },
    {
      "name": "Clerky",
      "permalink": "clerky",
      "url": "https://www.crunchbase.com/organization/clerky",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/lbi6qavvqe90a1dukgsf"
    }
  ],
  "sub_organizations": [
    {
      "name": "TaxJar",
      "permalink": "taxjar",
      "url": "https://www.crunchbase.com/organization/taxjar",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/oxcmztuoqx8fxif16x7d",
      "ownership_type": "subsidiary"
    },
    {
      "name": "RunKit",
      "permalink": "runkit",
      "url": "https://www.crunchbase.com/organization/runkit",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/qmki6lvzrflrpc2rwsuu",
      "ownership_type": "subsidiary"
    },
    {
      "name": "Privy",
      "permalink": "privy-4265",
      "url": "https://www.crunchbase.com/organization/privy-4265",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/3ba58d0645184a199a30a3f6c27bb7a1",
      "ownership_type": "subsidiary"
    }
  ],
  "exits": [
    {
      "name": "Paystack",
      "permalink": "paystack",
      "url": "https://www.crunchbase.com/organization/paystack",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/v1482999816/uph74pwwijksr7hybwzj.png",
      "short_description": "Paystack fintech company that facilitates online and offline payments for businesses across Africa."
    },
    {
      "name": "Step",
      "permalink": "step-c04b",
      "url": "https://www.crunchbase.com/organization/step-c04b",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/r50j29yi4furgqilcvmz",
      "short_description": "Step is a financial services company that builds mobile-based banking for teenagers."
    },
    {
      "name": "Bluedot",
      "permalink": "bluedot-technologies",
      "url": "https://www.crunchbase.com/organization/bluedot-technologies",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/i4hjbjgrgdigvjs0d1t2",
      "short_description": "Bluedot is a software company that develops applications for fleet management solutions and payment platforms for EV charging stations."
    }
  ],
  "key_people": [],
  "board_and_advisors": [
    {
      "name": "John Collison",
      "permalink": "john-collison",
      "url": "https://www.crunchbase.com/person/john-collison",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/a87f83359c974cecbcf5076584a73ebe",
      "role": "board member"
    },
    {
      "name": "Christa Davies",
      "permalink": "christa-davies",
      "url": "https://www.crunchbase.com/person/christa-davies",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/ea80c93664b7465e9c58591345c9e239",
      "role": "board member"
    },
    {
      "name": "Diane Greene",
      "permalink": "diane-greene",
      "url": "https://www.crunchbase.com/person/diane-greene",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/v1477025061/khjz8qplqf5ihosuqtlp.png",
      "role": "board member"
    }
  ],
  "similar_companies": [
    {
      "name": "Checkout.com",
      "permalink": "checkout-com",
      "url": "https://www.crunchbase.com/organization/checkout-com",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/wam8pfmhebyvp8tnnwvj"
    },
    {
      "name": "Airwallex",
      "permalink": "airwallex",
      "url": "https://www.crunchbase.com/organization/airwallex",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/gn0p9mvokm6iy38ztx4v"
    },
    {
      "name": "PayPal",
      "permalink": "paypal",
      "url": "https://www.crunchbase.com/organization/paypal",
      "image": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/v1447476896/lcrdrlh1hfa0nbl9ycy3.png"
    }
  ],
  "products": [
    {
      "name": "Stripe Payments",
      "description": "A payment-processing platform for accepting and managing online and in-person payments across multiple currencies and payment methods."
    },
    {
      "name": "Stripe Billing",
      "description": "A billing platform for recurring, usage-based, tiered, and one-time charges, including subscription management and revenue collection."
    },
    {
      "name": "Stripe Connect",
      "description": "A platform-payments service for onboarding accounts, routing funds, and managing payouts for marketplaces and software platforms."
    }
  ],
  "technology": {
    "monthly_website_visits": 124726443,
    "website_visits_change_pct": -0.0263481011829673,
    "app_downloads": 214757,
    "num_technologies_used": 71,
    "num_software_products_used": 66,
    "technologies": [
      {
        "name": "Google Font API",
        "categories": [
          "widgets"
        ]
      },
      {
        "name": "IPv6",
        "categories": [
          "server"
        ]
      }
    ],
    "software_used": [
      "HTML5",
      "BrowserStack",
      "HubSpot Marketing Hub",
      "Facebook",
      "jQuery"
    ]
  },
  "news": [
    {
      "title": "BREAKING: 25 Fastest-Growing Companies of 2026",
      "publisher": "Sourcery",
      "author": "Molly O’Shea",
      "url": "https://www.sourcery.vc/p/breaking-25-fastest-growing-companies",
      "date": "2026-12-14"
    },
    {
      "title": "COAX Software Joins the Stripe Partner Ecosystem and Receives a Stripe Partner Badge",
      "publisher": "EIN Presswire",
      "author": "Serhii Danyliuk",
      "url": "https://www.einpresswire.com/article/961609749/coax-software-joins-the-stripe-partner-ecosystem-and-receives-a-stripe-partner-badge",
      "date": "2026-12-10"
    },
    {
      "title": "SukuPay Launches Agentic Remittances: Send Money Home with One Sentence, No App Required",
      "publisher": "ACCESS Newswire",
      "author": "SukuPay",
      "url": "https://www.accessnewswire.com/newsroom/en/blockchain-and-cryptocurrency/sukupay-launches-agentic-remittances-send-money-home-with-one-sentenc-1548529",
      "date": "2026-12-10"
    }
  ],
  "awards": [
    {
      "title": "Summer 2026 Tax Compliance Software Market Leader",
      "description": "Stripe earned the Market Leader designation in FeaturedCustomers' Summer 2026 Tax Compliance Software Customer Success Report based on strong customer references and market share.",
      "date": "2026-06-30",
      "press_references": [
        {
          "title": "The Top Tax Compliance Software Vendors According to the FeaturedCustomers Summer 2026 Customer Success Report Rankings",
          "publisher": "EIN Presswire",
          "url": "https://www.einpresswire.com/article/923095089/the-top-tax-compliance-software-vendors-according-to-the-featuredcustomers-summer-2026-customer-success-report-rankings",
          "posted_on": "2026-06-30"
        }
      ]
    },
    {
      "title": "2025 Shoplazza Awards - AI Innovator",
      "description": "Stripe received an AI Innovator Award in the 2025 Shoplazza Awards for integrating AI across its payment and risk products.",
      "date": "2026-02-05",
      "press_references": [
        {
          "title": "Shoplazza Awards Mark Fourth Year as Merchants Shift Toward AI-Driven, Sustainable Growth, Spotlighted on the Nasdaq Tower in Times Square",
          "publisher": "PR Newswire",
          "url": "https://www.prnewswire.com/news-releases/shoplazza-awards-mark-fourth-year-as-merchants-shift-toward-ai-driven-sustainable-growth-spotlighted-on-the-nasdaq-tower-in-times-square-302679840.html",
          "posted_on": "2026-02-05"
        }
      ]
    },
    {
      "title": "Top 100 FinTech Companies 2025",
      "description": "Stripe was recognized at #10 in FinTech Magazine’s Top 100 FinTech Companies 2025 ranking.",
      "date": "2025-10-07",
      "press_references": [
        {
          "title": "FinTech Magazine Publishes Editorial Top 100 FinTech Companies 2025",
          "publisher": "PR Newswire",
          "url": "https://www.prnewswire.com/news-releases/fintech-magazine-publishes-editorial-top-100-fintech-companies-2025-302576084.html",
          "posted_on": "2025-10-07"
        }
      ]
    }
  ],
  "partnerships": [
    {
      "title": null,
      "description": "Stripe is the official payment solutions partner for the 2027 and 2029 Ryder Cup editions.",
      "date": "2026-12-09",
      "press_references": [
        {
          "title": "Ryder Cup adds Barings as latest worldwide partner for 2027 and 2029 editions",
          "publisher": "Sportcal",
          "url": "https://www.sportcal.com/news/ryder-cup-adds-barings-as-latest-worldwide-partner-for-2027-and-2029-editions/",
          "posted_on": "2026-12-09"
        }
      ]
    },
    {
      "title": null,
      "description": "Stripe announced a multiyear global partnership with the Mercedes-AMG PETRONAS F1 Team, becoming its Official Global Payments Partner. Stripe will support the team’s commercial and payment operations worldwide.",
      "date": "2026-10-20",
      "press_references": [
        {
          "title": "Stripe announces multiyear global partnership with Mercedes-AMG PETRONAS F1 Team",
          "publisher": "FX News Group",
          "url": "https://fxnewsgroup.com/forex-news/payments/stripe-announces-multiyear-global-partnership-with-mercedes-amg-petronas-f1-team/",
          "posted_on": "2026-10-20"
        }
      ]
    },
    {
      "title": null,
      "description": "Stripe and Brown Thomas Arnotts announced a new commercial partnership under which Stripe will process online payments across the retailer’s websites and mobile apps. The arrangement also supports Apple Pay and Klarna buy-now, pay-later options.",
      "date": "2026-09-18",
      "press_references": [
        {
          "title": "Stripe to take over online payments for Brown Thomas Arnotts",
          "publisher": "Irish Times",
          "url": "https://www.irishtimes.com/business/2026/09/18/stripe-to-take-over-online-payments-for-brown-thomas-arnotts/",
          "posted_on": "2026-09-18"
        }
      ]
    }
  ],
  "product_launches": [
    {
      "title": null,
      "description": "Stripe introduced a managed card program that lets businesses offer branded virtual cards linked to customers’ stablecoin balances. Stripe manages card processing, while businesses control the customer experience and earn eligible interchange revenue.",
      "date": "2026-12-02",
      "press_references": [
        {
          "title": "Stripe Powers Branded Stablecoin Cards for Businesses",
          "publisher": "PYMNTS.com",
          "url": "https://www.pymnts.com/cryptocurrency/2026/stripe-powers-branded-stablecoin-cards-for-businesses/",
          "posted_on": "2026-12-03"
        }
      ]
    },
    {
      "title": null,
      "description": "Stripe launched Stripe Treasury, a service described as helping manage finances using AI agents.",
      "date": "2026-10-21",
      "press_references": [
        {
          "title": "Stripe Launches Stripe Treasury To Manage Finances Using AI Agents",
          "publisher": "TradingView",
          "url": "https://www.tradingview.com/news/reuters.com,2026:newsml_FWN4671LN:0-stripe-launches-stripe-treasury-to-manage-finances-using-ai-agents/",
          "posted_on": "2026-10-21"
        }
      ]
    },
    {
      "title": null,
      "description": "Stripe Treasury is a programmable financial-services platform that lets businesses accept, hold, convert, and send funds through the Stripe Dashboard. It supports multiple currencies and international payments from a single account.",
      "date": "2026-08-19",
      "press_references": [
        {
          "title": "Stripe launches Stripe Treasury in Australia",
          "publisher": "FX News Group",
          "url": "https://fxnewsgroup.com/forex-news/payments/stripe-launches-stripe-treasury-in-australia/",
          "posted_on": "2026-08-19"
        }
      ]
    }
  ],
  "key_employee_changes": [
    {
      "title": null,
      "description": "Henri Stern assumed an additional leadership role overseeing Stripe’s cryptocurrency and stablecoin initiatives while remaining CEO and co-founder of Privy.",
      "date": "2026-10-05",
      "press_references": [
        {
          "title": "Stripe to Extend Stablecoin Cards to 100 Countries by Year End",
          "publisher": "PYMNTS.com",
          "url": "https://www.pymnts.com/cryptocurrency/2026/stripe-to-extend-stablecoin-cards-to-100-countries-by-year-end/",
          "posted_on": "2026-10-05"
        }
      ]
    },
    {
      "title": null,
      "description": "Connor Fitzgerald announced his departure from Stripe, where he led partnerships and helped develop collaborations including Stripe’s work with Visa.",
      "date": "2026-07-26",
      "press_references": [
        {
          "title": "Stripe合作伙伴关系负责人Connor Fitzgerald离职",
          "publisher": "PANews",
          "url": "https://www.panewslab.com/zh/articles/019fa242-f8b8-755f-8241-ae394d1bdb2b",
          "posted_on": "2026-07-26"
        }
      ]
    },
    {
      "title": null,
      "description": "Stripe appointed longtime revenue leader Eileen O’Mara as its new vice chair, moving her from the chief revenue officer role into a senior leadership position.",
      "date": "2026-06-22",
      "press_references": [
        {
          "title": "Stripe appoints Eileen O’Mara as its vice chair, Tyler Bryson as chief revenue officer",
          "publisher": "FX News Group",
          "url": "https://fxnewsgroup.com/forex-news/executives/stripe-appoints-eileen-omara-as-its-vice-chair-tyler-bryson-as-chief-revenue-officer/",
          "posted_on": "2026-06-22"
        }
      ]
    }
  ],
  "layoffs": [
    {
      "title": null,
      "description": null,
      "date": "2025-06-14",
      "press_references": [
        {
          "title": "Are Ireland’s tech layoffs down to an AI rout?",
          "publisher": "Irish Times",
          "url": "https://www.irishtimes.com/business/2025/06/14/are-irelands-tech-layoffs-down-to-an-ai-rout/",
          "posted_on": "2025-06-14"
        }
      ]
    },
    {
      "title": null,
      "description": null,
      "date": "2025-01-21",
      "press_references": [
        {
          "title": "Leaked memo: Stripe lays off 300 employees, mostly in product, engineering, and operations",
          "publisher": "Business Insider",
          "url": "https://www.businessinsider.com/stripe-layoffs-staff-payments-memo-2025-1",
          "posted_on": "2025-01-22"
        }
      ]
    },
    {
      "title": null,
      "description": null,
      "date": "2025-01-01",
      "press_references": [
        {
          "title": "Stripe's CEO has customers join manager meetings to share feedback — and Elon Musk says it's a 'good idea'",
          "publisher": "Business Insider",
          "url": "https://www.businessinsider.com/stripe-ceo-patrick-collison-customer-feedback-elon-musk-2025-4",
          "posted_on": "2025-04-11"
        }
      ]
    }
  ],
  "offices": [
    {
      "description": "Stripe is set to open a significantly expanded Chicago office at 350 North Orleans Street in the River North district, leasing just over 222,000 square feet to house growing local staff as it phases into the new space.",
      "opening_date": "2026-07-01",
      "press_references": [
        {
          "title": "Stripe set to more than double office space to 222K sf in River North high-rise",
          "publisher": "The Real Deal",
          "url": "https://therealdeal.com/chicago/2026/07/01/stripe-set-to-double-office-space-in-river-north-high-rise/",
          "posted_on": "2026-07-01"
        }
      ]
    },
    {
      "description": "Stripe opened a new Dublin site that will serve as one of its two global headquarters, alongside San Francisco.",
      "opening_date": "2025-10-09",
      "press_references": [
        {
          "title": "Ireland needs to develop 'our own indigenous enterprise' in light of US tariffs, Taoiseach says",
          "publisher": "Irish Examiner",
          "url": "https://www.irishexaminer.com/business/companies/arid-41721147.html",
          "posted_on": "2025-10-09"
        }
      ]
    },
    {
      "description": "Stripe opened a new global headquarters in Dublin to house expanding engineering, product, operations, and sales teams.",
      "opening_date": "2025-10-01",
      "press_references": [
        {
          "title": "Irish-founded fintech Stripe to acquire US billing platform Metronome",
          "publisher": "Silicon Republic",
          "url": "https://www.siliconrepublic.com/business/irish-founded-fintech-stripe-acquire-us-billing-platform-metronome",
          "posted_on": "2025-12-03"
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
- Price: $0.0033 per successful request ($3.30 per 1,000)
- Rate limit: 100 requests/minute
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
  "query": "stripe",
  "total_matches": 10,
  "results_count": 10,
  "results": [
    {
      "position": 1,
      "name": "Stripe",
      "permalink": "stripe",
      "uuid": "6f83ddd7-d637-61f8-06b2-438a0037605f",
      "url": "https://www.crunchbase.com/organization/stripe",
      "short_description": "Stripe provides financial infrastructure that supports online and in-person payments, billing, money movement, and financial services.",
      "logo": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/82700c1a09d149ef87c707c065d73317",
      "data_facets": [
        "aberdeen",
        "ai_insight",
        "apptopia",
        "bombora",
        "builtwith"
      ]
    },
    {
      "position": 4,
      "name": "Stripe & Stare",
      "permalink": "stripe-stare",
      "uuid": "11b03a89-7b16-498f-a0df-1d6e40a390ac",
      "url": "https://www.crunchbase.com/organization/stripe-stare",
      "short_description": "Stripe & Stare is an online retailer of fashion, sleepwear, and underwear brands.",
      "logo": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/ntarnzmobhsy9ncrkezt",
      "data_facets": [
        "aberdeen",
        "ai_insight",
        "builtwith",
        "company",
        "contact"
      ]
    },
    {
      "position": 5,
      "name": "Stripe-A-Zone",
      "permalink": "stripe-a-zone",
      "uuid": "4403450e-db6e-af54-a625-5602fb873a2a",
      "url": "https://www.crunchbase.com/organization/stripe-a-zone",
      "short_description": "Stripe-A-Zone is a services company into airport marking, parking lot striping, airport pavement markings, and sealcoating.",
      "logo": "https://images.crunchbase.com/image/upload/c_pad,h_256,w_256,f_auto,q_auto:eco,dpr_1/tb9chcrfvbwuqgsoyikj",
      "data_facets": [
        "aberdeen",
        "ai_insight",
        "bombora",
        "builtwith",
        "company"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
