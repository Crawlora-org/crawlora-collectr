# Crawlora Collectr API client for Java

The official Java client for Crawlora's hosted Collectr API. It exposes 11 endpoints covering trading card and sealed product discovery, set analytics, trending items, and public showcases. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-collectr</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-java-console) to get an API key.

```java
import net.crawlora.collectr.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.filters(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Collectr API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-collectr/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-collectr)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-java-api-docs)
