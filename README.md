# Apify B2B Lead & Enrichment Workflows (PeopleSearch.im)

Production-ready Python, TypeScript, n8n, and MCP workflow recipes powered by [PeopleSearch.im's 30 pay-per-result Apify Store Actors](https://peoplesearch.im/developers/apify) and [Remote MCP Server](https://peoplesearch.im/mcp).

- **No LinkedIn cookies or Apollo logins required.**
- **Pay per result on Apify** (or call the [PeopleSearch.im REST API & Remote MCP](https://peoplesearch.im/developers) directly with one-time credit packs from $5, misses auto-refunded).
- **Composable datasets:** chain funding, hiring, tech stack, GitHub engineering signals, SSL/CT subdomains, and Apollo / Sales Navigator URL exports in minutes.

## Ready-to-Run Profitable Apify Actors

### Lead URL Scrapers (No Login or Cookies)
| Actor | What it returns | Pay-per-event pricing | Apify Store |
| :--- | :--- | :--- | :--- |
| **Apollo URL Scraper** | Leads + LinkedIn + optional verified work emails from any Apollo people search URL | $0.002/lead · $0.02/email | [Open Actor](https://apify.com/peoplesearch/apollo-url-scraper?fpr=hz6zsg) |
| **LinkedIn Sales Navigator Scraper** | Leads + LinkedIn + optional verified work emails from any Sales Navigator search URL | $0.003/lead · $0.02/email | [Open Actor](https://apify.com/peoplesearch/linkedin-sales-navigator-scraper?fpr=hz6zsg) |

### Live Public-Web Company, Contact & Technical Signal Actors
| Actor | What it returns | Pricing | Apify Store |
| :--- | :--- | :--- | :--- |
| **Website Contact Details Scraper** | Emails, phones, LinkedIn, X, Instagram & Facebook links from any domain list | $0.003/site | [Open Actor](https://apify.com/peoplesearch/website-contact-scraper?fpr=hz6zsg) |
| **Tech Stack Detector** | 270+ CMS, CRM, analytics, ad pixels & ecommerce platforms (BuiltWith alternative) | $0.002/site | [Open Actor](https://apify.com/peoplesearch/tech-stack-detector?fpr=hz6zsg) |
| **Company Job Openings** | Live open jobs from Greenhouse, Lever, Ashby & Personio career boards | $0.004/co + $0.001/job | [Open Actor](https://apify.com/peoplesearch/company-job-openings?fpr=hz6zsg) |
| **SEC Form D Funding Leads** | Newly funded US startups from official SEC EDGAR Form D filings | $0.004/lead | [Open Actor](https://apify.com/peoplesearch/sec-form-d-funding-leads?fpr=hz6zsg) |
| **GitHub Organization & Engineering Signals** | Public repos, primary languages, followers & 30-day shipping velocity | $0.002/org | [Open Actor](https://apify.com/peoplesearch/github-org-intel?fpr=hz6zsg) |
| **SSL Certificate & CT Log Subdomain Finder** | TLS issuer, expiry countdown, SANs & Certificate Transparency subdomains | $0.002/domain | [Open Actor](https://apify.com/peoplesearch/ssl-ct-subdomains?fpr=hz6zsg) |
| **Domain WHOIS & Age Lookup** | Bulk RDAP registrar, creation date, domain age & expiry | $0.002/domain | [Open Actor](https://apify.com/peoplesearch/domain-whois-lookup?fpr=hz6zsg) |
| **Email Provider, MX, SPF & DMARC Checker** | Google Workspace / Microsoft 365 detection + full mail-auth audit | $0.001/domain | [Open Actor](https://apify.com/peoplesearch/email-provider-checker?fpr=hz6zsg) |
| **Impressum Scraper (DE/AT/CH)** | Managing directors (Geschaeftsfuehrer), Handelsregister & VAT ID | $0.004/imprint | [Open Actor](https://apify.com/peoplesearch/impressum-scraper?fpr=hz6zsg) |
| **NPI Registry Search (US Healthcare)** | US doctors, dentists, clinics, authorized officials & phones | $0.002/provider | [Open Actor](https://apify.com/peoplesearch/npi-registry-search?fpr=hz6zsg) |
| **Email List Cleaner** | Syntax, disposable domain, role-address, typo & MX hygiene | $0.0003/email | [Open Actor](https://apify.com/peoplesearch/email-list-cleaner?fpr=hz6zsg) |
| **Phone Number Validator** | E.164 formatting, country & mobile/landline classification | $0.0005/phone | [Open Actor](https://apify.com/peoplesearch/phone-number-validator?fpr=hz6zsg) |

Browse all 30 Actors and direct REST/MCP docs at [peoplesearch.im/developers/apify](https://peoplesearch.im/developers/apify).

## Included Workflows

1. [python/apollo_url_to_csv.py](python/apollo_url_to_csv.py): Export any Apollo people search URL with verified work emails to CSV.
2. [python/funding_to_contacts_pipeline.py](python/funding_to_contacts_pipeline.py): Multi-stage B2B signal pipeline (SEC Form D -> Website Contact Scraper -> Tech Stack Detector -> GitHub Org Intel).
3. [typescript/sales_nav_and_signals.ts](typescript/sales_nav_and_signals.ts): Sales Navigator URL lead export paired with live ATS job openings and TLS/CT subdomain signals.
4. [n8n/apify-b2b-enrichment-workflow.json](n8n/apify-b2b-enrichment-workflow.json): Importable n8n workflow running Apify contact + tech stack enrichment over a domain list.
5. [mcp/apify-and-peoplesearch-mcp.json](mcp/apify-and-peoplesearch-mcp.json): Ready MCP configuration for Claude Desktop, Cursor, and Windsurf combining `https://peoplesearch.im/api/mcp` with `peoplesearch-mcp`.

## Direct REST API & Remote MCP Alternative

If you prefer calling endpoints directly without Apify, grab 10 free credits at [peoplesearch.im/developers](https://peoplesearch.im/developers) (one-time credit packs from $5, never expire, misses auto-refunded):

- **Remote MCP Server (OAuth 2.1 / Bearer):** `https://peoplesearch.im/api/mcp`
- **npm SDK & MCP stdio:** `npm install peoplesearch` · `npx -y peoplesearch-mcp`
- **Python SDK:** `pip install peoplesearch`
- **Verified n8n Node:** `n8n-nodes-peoplesearch` ([guide](https://peoplesearch.im/developers/n8n))
- **HTTP 402 Agent Payments (no account):** x402 (Base USDC) and Stripe MPP (Tempo USDC.e) at `/api/pay/*`

## License

MIT

## Postman API Network & HTTP 402 Pay-Per-Call (x402 / Stripe MPP)

- **Public Postman Workspace (all 29 live endpoints):** [PeopleSearch.im on Postman API Network](https://www.postman.com/peoplesearchim/peoplesearch-im-people-search-email-finder-api/overview)
- **12 HTTP 402 Pay-Per-Call Endpoints (no API key or subscription):** [`/.well-known/x402.json`](https://peoplesearch.im/.well-known/x402.json) covers 6 instant company/domain intelligence endpoints ($0.01 to $0.02/call) plus 6 B2B people and verified email endpoints over Base USDC (x402) and Stripe MPP.
- **OpenAPI 3.1 Spec:** [`https://peoplesearch.im/openapi.json`](https://peoplesearch.im/openapi.json)
