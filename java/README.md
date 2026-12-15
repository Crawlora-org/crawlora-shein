# Crawlora SHEIN API client for Java

The official Java client for Crawlora's hosted SHEIN API. It exposes 17 endpoints covering country catalogs, brands, product categories, search, deals, and storefronts. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-shein</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-java-console) to get an API key.

```java
import net.crawlora.shein.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.countries(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported SHEIN API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-shein/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-shein)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=shein-java-api-docs)
