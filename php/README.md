# Crawlora Collectr API client for PHP (`crawlora/collectr`)

This PHP package calls Crawlora's hosted Collectr API at `https://api.crawlora.net/api/v1`. It exposes 11 endpoints covering trading card and sealed product discovery, set analytics, trending items, and public showcases. It does not call or scrape Collectr directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-php-pricing)

## Install

```sh
composer require crawlora/collectr
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Collectr\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("collectr-filters", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 11 API operations.

## Supported Collectr API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-collectr/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-collectr). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-collectr/blob/main/docs/usage.md).
