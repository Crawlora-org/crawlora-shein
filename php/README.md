# Crawlora SHEIN API client for PHP (`crawlora/shein`)

This PHP package calls Crawlora's hosted SHEIN API at `https://api.crawlora.net/api/v1`. It exposes 17 endpoints covering country catalogs, brands, product categories, search, deals, and storefronts. It does not call or scrape SHEIN directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-php-pricing)

## Install

```sh
composer require crawlora/shein
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Shein\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("shein-countries", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 17 API operations.

## Supported SHEIN API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shein/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-shein). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-shein/blob/main/docs/usage.md).
