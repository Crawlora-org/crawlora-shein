<?php

declare(strict_types=1);

namespace Crawlora\Shein;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'shein';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 17;
    public const OPERATION_IDS = ["shein-brands", "shein-categories", "shein-category-filters", "shein-category-goods", "shein-category-nav", "shein-countries", "shein-deals-products", "shein-deals-tabs", "shein-products-aggregation-filters", "shein-products-detail", "shein-products-search", "shein-search-autocomplete", "shein-search-keywords", "shein-store", "shein-store-products", "shein-trending-categories", "shein-trending-filters"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"shein-brands": {"bodyParam": null, "bodyRequired": false, "id": "shein-brands", "method": "GET", "params": [], "path": "/shein/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-categories": {"bodyParam": null, "bodyRequired": false, "id": "shein-categories", "method": "GET", "params": [], "path": "/shein/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-category-filters": {"bodyParam": null, "bodyRequired": false, "id": "shein-category-filters", "method": "GET", "params": [{"description": "Numeric SHEIN category id", "in": "query", "name": "cat_id", "required": true, "type": "string", "x-example": "1766"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/category/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cat_id", "required": true, "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-category-goods": {"bodyParam": null, "bodyRequired": false, "id": "shein-category-goods", "method": "GET", "params": [{"description": "Numeric SHEIN category id", "in": "query", "name": "cat_id", "required": true, "type": "string", "x-example": "1727"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-20 (default 20)", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "SHEIN sort code: a non-negative integer. `0` is the default (recommended). Other codes are accepted and forwarded as-is; the full code-to-meaning mapping has not been live-verified yet (see the endpoint markdown), so callers relying on a specific ordering should confirm behavior empirically.", "in": "query", "name": "sort", "type": "string", "x-example": "0"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/category/goods", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cat_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "sort", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-category-nav": {"bodyParam": null, "bodyRequired": false, "id": "shein-category-nav", "method": "GET", "params": [{"description": "Numeric SHEIN category id", "in": "query", "name": "cat_id", "required": true, "type": "string", "x-example": "1766"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/category/nav", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cat_id", "required": true, "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-countries": {"bodyParam": null, "bodyRequired": false, "id": "shein-countries", "method": "GET", "params": [], "path": "/shein/countries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-deals-products": {"bodyParam": null, "bodyRequired": false, "id": "shein-deals-products", "method": "GET", "params": [{"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Products per page, 1-20 (default 10)", "in": "query", "name": "page_size", "type": "integer", "x-example": 10}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/deals/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-deals-tabs": {"bodyParam": null, "bodyRequired": false, "id": "shein-deals-tabs", "method": "GET", "params": [], "path": "/shein/deals/tabs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-products-aggregation-filters": {"bodyParam": null, "bodyRequired": false, "id": "shein-products-aggregation-filters", "method": "POST", "params": [{"description": "Free-text search query", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "dress"}, {"description": "Numeric SHEIN category id, narrows the facets", "in": "query", "name": "cat_id", "type": "string", "x-example": "12476"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/products/aggregation-filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "required": true, "type": "string"}, {"in": "query", "name": "cat_id", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-products-detail": {"bodyParam": null, "bodyRequired": false, "id": "shein-products-detail", "method": "GET", "params": [{"description": "Numeric SHEIN goods id (from a search result's goods_id)", "in": "query", "name": "goods_id", "required": true, "type": "string", "x-example": "163003837"}, {"description": "SHEIN goods serial number (accepted but currently ignored)", "in": "query", "name": "goods_sn", "type": "string", "x-example": "sz25081193234595996"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/products/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "goods_id", "required": true, "type": "string"}, {"in": "query", "name": "goods_sn", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-products-search": {"bodyParam": null, "bodyRequired": false, "id": "shein-products-search", "method": "POST", "params": [{"description": "Free-text search query", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "dress"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-20 (default 20)", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "SHEIN sort code: a non-negative integer. `0` is the default (recommended). Other codes are accepted and forwarded as-is; the full code-to-meaning mapping has not been live-verified yet (see the endpoint markdown), so callers relying on a specific ordering should confirm behavior empirically.", "in": "query", "name": "sort", "type": "string", "x-example": "0"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/products/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "sort", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-search-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "shein-search-autocomplete", "method": "POST", "params": [{"description": "Partial search query", "in": "query", "name": "word", "required": true, "type": "string", "x-example": "dres"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/search/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "word", "required": true, "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-search-keywords": {"bodyParam": null, "bodyRequired": false, "id": "shein-search-keywords", "method": "POST", "params": [{"description": "Keyword scene: 1-64 letters, digits or underscores. Only trendStoreChannel is verified.", "in": "query", "name": "scene", "type": "string", "x-example": "trendStoreChannel"}, {"description": "Keyword type: a 1-3 digit number. Only 1 is verified.", "in": "query", "name": "word_type", "type": "string", "x-example": "1"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/search/keywords", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "scene", "type": "string"}, {"in": "query", "name": "word_type", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-store": {"bodyParam": null, "bodyRequired": false, "id": "shein-store", "method": "GET", "params": [{"description": "Numeric SHEIN store code, as returned in product cards", "in": "query", "name": "store_code", "required": true, "type": "string", "x-example": "1813776918"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/store", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_code", "required": true, "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-store-products": {"bodyParam": null, "bodyRequired": false, "id": "shein-store-products", "method": "GET", "params": [{"description": "Numeric SHEIN store code", "in": "query", "name": "store_code", "required": true, "type": "string", "x-example": "1813776918"}, {"description": "Numeric store category id from /shein/store", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "1766"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Products per page, 1-20 (default 20)", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/store/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_code", "required": true, "type": "string"}, {"in": "query", "name": "category_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-trending-categories": {"bodyParam": null, "bodyRequired": false, "id": "shein-trending-categories", "method": "GET", "params": [], "path": "/shein/trending/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-trending-filters": {"bodyParam": null, "bodyRequired": false, "id": "shein-trending-filters", "method": "GET", "params": [], "path": "/shein/trending/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-shein-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function brands(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-brands", $params, $responseType);
    }
    public function categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-categories", $params, $responseType);
    }
    public function category_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-category-filters", $params, $responseType);
    }
    public function category_goods(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-category-goods", $params, $responseType);
    }
    public function category_nav(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-category-nav", $params, $responseType);
    }
    public function countries(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-countries", $params, $responseType);
    }
    public function deals_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-deals-products", $params, $responseType);
    }
    public function deals_tabs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-deals-tabs", $params, $responseType);
    }
    public function products_aggregation_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-products-aggregation-filters", $params, $responseType);
    }
    public function products_detail(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-products-detail", $params, $responseType);
    }
    public function products_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-products-search", $params, $responseType);
    }
    public function search_autocomplete(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-search-autocomplete", $params, $responseType);
    }
    public function search_keywords(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-search-keywords", $params, $responseType);
    }
    public function store(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-store", $params, $responseType);
    }
    public function store_products(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-store-products", $params, $responseType);
    }
    public function trending_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-trending-categories", $params, $responseType);
    }
    public function trending_filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("shein-trending-filters", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
