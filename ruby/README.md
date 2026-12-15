# Crawlora SHEIN API client for Ruby (`crawlora-shein`)

This Ruby gem calls Crawlora's hosted SHEIN API at `https://api.crawlora.net/api/v1`. It exposes 17 endpoints covering country catalogs, brands, product categories, search, deals, and storefronts; it does not call or scrape SHEIN directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-pricing)

## Install

```ruby
gem "crawlora-shein"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/shein"

client = Crawlora::Shein::Client.new
result = client.request("shein-countries", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 17 API operations.

```ruby
client = Crawlora::Shein::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported SHEIN API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shein/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-shein) for account setup, the API operation reference, and release history.
