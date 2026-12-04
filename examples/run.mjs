// Run the Otodom Scraper & Price Drop Monitor on Apify and print the results.
// Usage:
//   npm install apify-client
//   export APIFY_TOKEN=your_token
//   node examples/run.mjs
import { readFile } from 'node:fs/promises';
import { ApifyClient } from 'apify-client';

const ACTOR_ID = 'webdoc/otodom-deal-monitor';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set the APIFY_TOKEN environment variable first.');
    process.exit(1);
}

const input = JSON.parse(await readFile(new URL('./input.json', import.meta.url), 'utf8'));
const client = new ApifyClient({ token });

const run = await client.actor(ACTOR_ID).call(input);
const { items } = await client.dataset(run.defaultDatasetId).listItems();

console.log(`${items.length} listings`);
for (const item of items) {
    console.log([item.changeType ?? '', item.price, item.pricePerM2, item.discountVsMedianPct, item.url].join(' | '));
}
