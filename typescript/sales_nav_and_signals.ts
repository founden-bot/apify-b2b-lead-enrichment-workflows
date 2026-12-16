/**
 * Export leads from a LinkedIn Sales Navigator URL and enrich target domains with live ATS hiring
 * signals and TLS/Certificate Transparency subdomains using Apify Actors.
 *
 * Install:
 *   npm install apify-client
 */
import { ApifyClient } from "apify-client";

async function main() {
  const token = process.env.APIFY_TOKEN;
  if (!token) throw new Error("Set APIFY_TOKEN in your environment.");

  const client = new ApifyClient({ token });

  const searchUrl = process.argv[2];
  if (searchUrl) {
    const navRun = await client.actor("peoplesearch/linkedin-sales-navigator-scraper").call({
      searchUrl,
      maxResults: 50,
      includeEmails: true,
    });
    const { items: leads } = await client.dataset(navRun.defaultDatasetId).listItems();
    console.log("Sales Navigator leads exported:", leads.length);
  }

  const domains = ["stripe.com", "vercel.com", "supabase.com"];
  const [jobsRun, sslRun] = await Promise.all([
    client.actor("peoplesearch/company-job-openings").call({ websites: domains, outputMode: "companies" }),
    client.actor("peoplesearch/ssl-ct-subdomains").call({ domains }),
  ]);

  const [{ items: jobs }, { items: ssl }] = await Promise.all([
    client.dataset(jobsRun.defaultDatasetId).listItems(),
    client.dataset(sslRun.defaultDatasetId).listItems(),
  ]);

  console.log(JSON.stringify({ jobs, ssl }, null, 2));
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
