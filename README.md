# Otodom Scraper & Price Drop Monitor (Poland real estate)

Scrape **Otodom.pl** listings and get **new offers and price drops** as JSON, CSV or Excel. Every listing comes with **price per m² compared with the median of your search**, so underpriced flats, houses and plots land at the top.

**▶ Run it in the cloud, no setup: [Otodom Scraper on Apify](https://apify.com/webdoc/otodom-deal-monitor)**

This repository holds ready-to-use examples (Python, Node.js, cURL) for calling the scraper from your own code, Google Sheets or a cron job.

> 🇵🇱 **Po polsku:** monitor spadków cen mieszkań na Otodom. Wklejasz link do wyszukiwania, dostajesz nowe ogłoszenia i obniżki cen z ceną za m² na tle mediany okolicy. Opis po polsku niżej.

## What you get

| Field | Example |
|---|---|
| `title`, `url` | listing title and link |
| `price`, `pricePerM2`, `areaM2`, `rooms`, `floor` | 699000, 12482.14, 56, 3, 2 |
| `province`, `city`, `district` | małopolskie, Kraków, Podgórze |
| `ownerType` | private owner, agency or developer |
| `changeType`, `previousPrice`, `priceDropPln`, `priceDropPct` | `price_drop`, 749000, 50000, 6.68 |
| `medianPricePerM2InSearch`, `discountVsMedianPct` | how far below the local median the offer is |

No personal data: names of private sellers and agents are never exported.

## Quick start

1. Set up a search on otodom.pl with your filters (city, district, area, rooms) and copy the URL from the address bar.
2. Open the [Otodom Scraper](https://apify.com/webdoc/otodom-deal-monitor), paste the URL into **Otodom search URLs** and click **Start**.
3. For monitoring, turn on **Only new listings and price drops** and add a daily **Schedule**. The first run saves a baseline, every next run returns only changes.

Or call it from code with your [Apify API token](https://console.apify.com/settings/integrations):

### Python

```bash
pip install apify-client
export APIFY_TOKEN=your_token
python examples/run.py
```

### Node.js

```bash
npm install apify-client
export APIFY_TOKEN=your_token
node examples/run.mjs
```

### cURL

```bash
curl -X POST "https://api.apify.com/v2/acts/webdoc~otodom-deal-monitor/run-sync-get-dataset-items?token=$APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d @examples/input.json
```

## Input

| Field | Type | Description |
|---|---|---|
| `searchUrls` | array | Otodom search URLs (any city and filters) |
| `onlyChanges` | boolean | Return only new listings and price drops since the last run |
| `minPriceDropPct` | integer | Minimum price drop in % |
| `minDiscountVsMedianPct` | integer | Minimum discount vs the search median in % |
| `maxPricePerM2` | integer | Max price per m² (PLN) |
| `minAreaM2`, `maxAreaM2` | integer | Area range (m²) |
| `ownerType` | string | `any`, or only private owners / agencies / developers |
| `maxPagesPerSearch` | integer | Pages per search (default 3) |
| `maxItems` | integer | Max results (default 200) |

See [`examples/input.json`](examples/input.json).

## Pricing

Pay per result: **$2 per 1,000 listings** on the free Apify plan, cheaper on paid plans (down to $1.40). In monitoring mode you pay only for new listings and price drops. The free Apify plan ($5 of monthly credit) covers about 2,500 listings a month.

## Use cases

- **Investors and flippers**: be first on price cuts and offers below the local median.
- **Agents**: track new supply and price changes in your area.
- **Buyers**: stop scrolling the same listings every morning.
- **Analysts**: price per m² by district, time on market, price history.

## 🇵🇱 Po polsku

**Otodom scraper i monitor spadków cen mieszkań.** Wklej link do wyszukiwania z Otodom (miasto, dzielnica, metraż, liczba pokoi), a narzędzie zwróci ogłoszenia z ceną, ceną za m², metrażem, piętrem, lokalizacją i typem sprzedającego. Przy każdej ofercie widać, o ile procent jest tańsza od mediany ceny za m² w Twoim wyszukiwaniu.

W trybie monitoringu (**Only new listings and price drops**) z codziennym harmonogramem dostajesz tylko nowe ogłoszenia i obniżki cen. Wyniki pobierzesz do Excela, CSV, Google Sheets albo dostaniesz mailem.

Gotowe przykłady dla miast: [Kraków](https://apify.com/webdoc/otodom-deal-monitor/examples/spadki-cen-mieszkan-krakow-monitor-otodom), [Wrocław](https://apify.com/webdoc/otodom-deal-monitor/examples/spadki-cen-mieszkan-wroclaw-monitor-otodom), [Gdańsk](https://apify.com/webdoc/otodom-deal-monitor/examples/spadki-cen-mieszkan-gdansk-monitor-otodom), [Poznań](https://apify.com/webdoc/otodom-deal-monitor/examples/spadki-cen-mieszkan-poznan-monitor-otodom), [Łódź](https://apify.com/webdoc/otodom-deal-monitor/examples/spadki-cen-mieszkan-lodz-monitor-otodom).

**[Uruchom monitor Otodom →](https://apify.com/webdoc/otodom-deal-monitor)**

## Other scrapers by WebDoc

- [Baza Konkurencyjności scraper](https://github.com/webdoccompl/baza-konkurencyjnosci-scraper): daily alerts about new requests for quotation (zapytania ofertowe) from EU-funded projects in Poland.

## Disclaimer

This project is not affiliated with, endorsed by or connected to Otodom or its owners. Use the data in line with applicable law, including GDPR, and the website's terms.

## License

Examples in this repository: MIT.
