# Crawlora Collectr API client for Ruby (`crawlora-collectr`)

This Ruby gem calls Crawlora's hosted Collectr API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering trading card and sealed product discovery, set analytics, trending items, and public showcases; it does not call or scrape Collectr directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-pricing)

## Install

```ruby
gem "crawlora-collectr"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/collectr"

client = Crawlora::Collectr::Client.new
result = client.request("collectr-filters", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 11 API operations.

```ruby
client = Crawlora::Collectr::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Collectr API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-collectr/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-collectr) for account setup, the API operation reference, and release history.
