# Collectr API endpoint reference and client usage

This reference lists all 11 public Collectr API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/collectr`, `crawlora-collectr`, and `crawlora-collectr` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Collectr locally; Crawlora is independent from and not endorsed by Collectr or its owners.

The package tracks the public API contract revision `sha256:c66fdf887fb9885f82df76e2abce7a7405731a6524e4b052f467740cd0fe51b1` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `collectr`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `filters` | `filters` | `collectr.filters` | `GET /collectr/filters` | `kind` (query, optional; values: `categories`, `filters`, `sorts`, `grades`, `currencies`) | List the values Collectr search parameters accept |
| `product` | `product` | `collectr.product` | `GET /collectr/product` | `id` (query, required) | Get a Collectr product with prices and price history |
| `search` | `search` | `collectr.search` | `GET /collectr/search` | `q` (query, optional), `category` (query, optional), `type` (query, optional; values: `cards`, `sealed`), `language` (query, optional; values: `en`, `jp`, `cn`), `set_id` (query, optional), `min_value` (query, optional), `max_value` (query, optional), `sort` (query, optional; values: `price`, `priceChange`, `cardNumber`, `productName`, `dateAdded`, `percentChange`, `trendingToday`), `order` (query, optional; values: `asc`, `desc`), `offset` (query, optional), `stacked` (query, optional) | Search the Collectr card and sealed product catalog |
| `setAnalytics` | `set_analytics` | `collectr.set_analytics` | `GET /collectr/set-analytics` | `set_id` (query, required) | Get the analytics of a Collectr set |
| `sets` | `sets` | `collectr.sets` | `GET /collectr/sets` | `category` (query, required), `language` (query, optional; values: `en`, `jp`, `cn`, `dex`) | List the sets of a Collectr game |
| `showcase` | `showcase` | `collectr.showcase` | `GET /collectr/showcase` | `profile` (query, required), `q` (query, optional), `category` (query, optional), `type` (query, optional; values: `cards`, `sealed`), `language` (query, optional; values: `en`, `jp`, `cn`), `grading` (query, optional; values: `graded`, `ungraded`), `watchlist` (query, optional), `min_value` (query, optional), `max_value` (query, optional), `collection` (query, optional), `offset` (query, optional), `stacked` (query, optional) | Read one public Collectr showcase and its holdings |
| `showcaseBanners` | `showcase_banners` | `collectr.showcase_banners` | `GET /collectr/showcase-banners` | — | List the hero banners of Collectr's showcase page |
| `showcaseCategories` | `showcase_categories` | `collectr.showcase_categories` | `GET /collectr/showcase-categories` | — | List the game chips of Collectr's showcase page |
| `showcases` | `showcases` | `collectr.showcases` | `GET /collectr/showcases` | `limit` (query, optional), `offset` (query, optional) | List Collectr's public showcases |
| `suggest` | `suggest` | `collectr.suggest` | `GET /collectr/suggest` | `q` (query, required), `set_id` (query, optional) | Autocomplete Collectr product names |
| `trending` | `trending` | `collectr.trending` | `GET /collectr/trending` | — | List the products trending on Collectr |

## Client forms

- JavaScript: import `CollectrClient` (also exported as `Client`) from `@crawlora-org/collectr`; use `new CollectrClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `CollectrClient` (also exported as `Client`) from `crawlora_collectr`; use `with CollectrClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncCollectrClient`, used with `async with` and `await`.
- Rust: add `crawlora-collectr` with Cargo; import `Client` and the generated operation parameter struct, then call `client.collectr.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-collectr/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
