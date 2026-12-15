# crawlora-shein — SHEIN API client for Python

Python client for Crawlora's hosted SHEIN API. It exposes 17 API endpoints covering country catalogs, brands, product categories, search, deals, and storefronts. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-python-homepage); the package does not run a browser or scrape
SHEIN locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
SHEIN or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-python-pricing)

## Install

```sh
python -m pip install crawlora-shein
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_shein import SheinClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SheinClient(api_key=api_key) as client:
    result_1 = client.countries()
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `SheinClient`. Operation
methods are available directly in snake_case and through the `shein`
group. The async package client is `AsyncSheinClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shein/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-shein/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_shein import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.countries()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-shein/blob/main/examples/python.py) for a complete usage example.

## Supported SHEIN API endpoints

This package exposes every route below through direct snake_case methods and the `shein` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-shein/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
