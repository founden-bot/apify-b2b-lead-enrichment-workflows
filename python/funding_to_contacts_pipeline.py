"""Multi-stage B2B signal pipeline on Apify:
1. Pull newly funded startups from SEC Form D filings (peoplesearch/sec-form-d-funding-leads)
2. Enrich target domains with live website contacts (peoplesearch/website-contact-scraper)
3. Detect tech stack (peoplesearch/tech-stack-detector) and GitHub shipping velocity (peoplesearch/github-org-intel)

Install:
    pip install apify-client
"""

import json
import os
from apify_client import ApifyClient


def main() -> None:
    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise RuntimeError("Set APIFY_TOKEN in your environment.")

    client = ApifyClient(token)

    funding_run = client.actor("peoplesearch/sec-form-d-funding-leads").call(
        run_input={"daysBack": 7, "minAmountSold": 1000000, "maxResults": 25}
    )
    filings = list(client.dataset(funding_run["defaultDatasetId"]).iterate_items())
    print(f"Stage 1: {len(filings)} SEC Form D filings retrieved.")

    domains = ["stripe.com", "linear.app", "posthog.com"]

    contacts_run = client.actor("peoplesearch/website-contact-scraper").call(
        run_input={"websites": domains, "maxPagesPerSite": 3, "companyDomainEmailsOnly": True}
    )
    contacts = {r.get("domain"): r for r in client.dataset(contacts_run["defaultDatasetId"]).iterate_items()}

    tech_run = client.actor("peoplesearch/tech-stack-detector").call(
        run_input={"websites": domains}
    )
    tech = {r.get("domain"): r for r in client.dataset(tech_run["defaultDatasetId"]).iterate_items()}

    gh_run = client.actor("peoplesearch/github-org-intel").call(
        run_input={"orgs": domains}
    )
    gh = {r.get("org"): r for r in client.dataset(gh_run["defaultDatasetId"]).iterate_items()}

    enriched = []
    for d in domains:
        enriched.append({
            "domain": d,
            "contacts": contacts.get(d, {}),
            "techStack": tech.get(d, {}),
            "github": gh.get(d.split(".")[0], {}),
        })

    print(json.dumps(enriched, indent=2))


if __name__ == "__main__":
    main()
