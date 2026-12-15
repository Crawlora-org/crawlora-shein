# @crawlora-org/shein — SHEIN API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted SHEIN API.
It exposes 17 API endpoints for country catalogs, brands, product categories, search, deals, and storefronts through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-javascript-homepage). It does not run a browser or scrape SHEIN locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by SHEIN or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-javascript-pricing)

## Install

```sh
npm install @crawlora-org/shein
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { SheinClient } from "@crawlora-org/shein";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new SheinClient({ apiKey });
const result1 = await client.countries({});
console.log(result1);
const result2 = await client.categories({});
console.log(result2);
```

The client also exports `Client` as an alias for `SheinClient`. Operation
methods are available directly in camelCase and through the `shein`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-shein/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-shein/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported SHEIN API endpoints

This package exposes each route below as a direct method and through the `shein` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shein/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/shein/brands` | `shein-brands` | SHEIN brand channel categories |
| `GET` | `/shein/categories` | `shein-categories` | SHEIN category tree and global filters |
| `GET` | `/shein/category/filters` | `shein-category-filters` | SHEIN category filter facets |
| `GET` | `/shein/category/goods` | `shein-category-goods` | SHEIN category product listing |
| `GET` | `/shein/category/nav` | `shein-category-nav` | SHEIN category nav tabs |
| `GET` | `/shein/countries` | `shein-countries` | SHEIN storefront countries |
| `GET` | `/shein/deals/products` | `shein-deals-products` | SHEIN coupon and deal products |
| `GET` | `/shein/deals/tabs` | `shein-deals-tabs` | SHEIN deal category tabs |
| `POST` | `/shein/products/aggregation-filters` | `shein-products-aggregation-filters` | SHEIN search aggregation filters |
| `GET` | `/shein/products/detail` | `shein-products-detail` | SHEIN product detail |
| `POST` | `/shein/products/search` | `shein-products-search` | SHEIN product search |
| `POST` | `/shein/search/autocomplete` | `shein-search-autocomplete` | SHEIN search autocomplete |
| `POST` | `/shein/search/keywords` | `shein-search-keywords` | SHEIN trending search keywords |
| `GET` | `/shein/store` | `shein-store` | SHEIN store profile and categories |
| `GET` | `/shein/store/products` | `shein-store-products` | SHEIN store category products |
| `GET` | `/shein/trending/categories` | `shein-trending-categories` | SHEIN trending categories |
| `GET` | `/shein/trending/filters` | `shein-trending-filters` | SHEIN trending filters |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
