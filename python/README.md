# crawlora-collectr — Collectr API client for Python

Python client for Crawlora's hosted Collectr API. It exposes 11 API endpoints covering trading card and sealed product discovery, set analytics, trending items, and public showcases. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-python-homepage); the package does not run a browser or scrape
Collectr locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Collectr or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-python-pricing)

## Install

```sh
python -m pip install crawlora-collectr
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=collectr-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_collectr import CollectrClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CollectrClient(api_key=api_key) as client:
    result_1 = client.filters()
    print(result_1)
    result_2 = client.search(q='charizard', category=3)
    print(result_2)
```

The package also exports `Client` as an alias for `CollectrClient`. Operation
methods are available directly in snake_case and through the `collectr`
group. The async package client is `AsyncCollectrClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-collectr/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-collectr/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_collectr import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.filters()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-collectr/blob/main/examples/python.py) for a complete usage example.

## Supported Collectr API endpoints

This package exposes every route below through direct snake_case methods and the `collectr` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-collectr/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
