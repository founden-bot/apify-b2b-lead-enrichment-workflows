"""Export leads with optional live-verified work emails from an Apollo.io search URL via Apify.

Install:
    pip install apify-client

Run:
    export APIFY_TOKEN="apify_api_..."
    python python/apollo_url_to_csv.py "https://app.apollo.io/#/people?personTitles[]=vp%20sales&personLocations[]=United%20States" 50
"""

import csv
import os
import sys
from apify_client import ApifyClient


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python apollo_url_to_csv.py <apollo_search_url> [max_results]")
        sys.exit(1)

    token = os.environ.get("APIFY_TOKEN")
    if not token:
        raise RuntimeError("Set APIFY_TOKEN in your environment.")

    search_url = sys.argv[1]
    max_results = int(sys.argv[2]) if len(sys.argv) > 2 else 50
    out_file = "apollo_leads.csv"

    client = ApifyClient(token)
    run = client.actor("peoplesearch/apollo-url-scraper").call(
        run_input={
            "searchUrl": search_url,
            "maxResults": max_results,
            "includeEmails": True,
        }
    )

    items = list(client.dataset(run["defaultDatasetId"]).iterate_items())
    if not items:
        print("No leads returned.")
        return

    fields = ["fullName", "jobTitle", "companyName", "companyWebsite", "location", "linkedinUrl", "email", "emailStatus"]
    with open(out_file, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(items)

    print(f"Wrote {len(items)} leads to {out_file}")


if __name__ == "__main__":
    main()
