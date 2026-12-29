# @crawlora-org/collectr — Collectr API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Collectr API.
It exposes 11 API endpoints for trading card and sealed product discovery, set analytics, trending items, and public showcases through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-javascript-homepage). It does not run a browser or scrape Collectr locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Collectr or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-javascript-pricing)

## Install

```sh
npm install @crawlora-org/collectr
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { CollectrClient } from "@crawlora-org/collectr";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CollectrClient({ apiKey });
const result1 = await client.filters({});
console.log(result1);
const result2 = await client.search({ q: "charizard", category: 3 });
console.log(result2);
```

The client also exports `Client` as an alias for `CollectrClient`. Operation
methods are available directly in camelCase and through the `collectr`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-collectr/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-collectr/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Collectr API endpoints

This package exposes each route below as a direct method and through the `collectr` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-collectr/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/collectr/filters` | `collectr-filters` | List the values Collectr search parameters accept |
| `GET` | `/collectr/product` | `collectr-product` | Get a Collectr product with prices and price history |
| `GET` | `/collectr/search` | `collectr-search` | Search the Collectr card and sealed product catalog |
| `GET` | `/collectr/set-analytics` | `collectr-set-analytics` | Get the analytics of a Collectr set |
| `GET` | `/collectr/sets` | `collectr-sets` | List the sets of a Collectr game |
| `GET` | `/collectr/showcase` | `collectr-showcase` | Read one public Collectr showcase and its holdings |
| `GET` | `/collectr/showcase-banners` | `collectr-showcase-banners` | List the hero banners of Collectr's showcase page |
| `GET` | `/collectr/showcase-categories` | `collectr-showcase-categories` | List the game chips of Collectr's showcase page |
| `GET` | `/collectr/showcases` | `collectr-showcases` | List Collectr's public showcases |
| `GET` | `/collectr/suggest` | `collectr-suggest` | Autocomplete Collectr product names |
| `GET` | `/collectr/trending` | `collectr-trending` | List the products trending on Collectr |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
