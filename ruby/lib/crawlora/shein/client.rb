require "json"
require "net/http"
require "uri"

module Crawlora
  module Shein
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"shein-brands": {"bodyParam": null, "bodyRequired": false, "id": "shein-brands", "method": "GET", "params": [], "path": "/shein/brands", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-categories": {"bodyParam": null, "bodyRequired": false, "id": "shein-categories", "method": "GET", "params": [], "path": "/shein/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-category-filters": {"bodyParam": null, "bodyRequired": false, "id": "shein-category-filters", "method": "GET", "params": [{"description": "Numeric SHEIN category id", "in": "query", "name": "cat_id", "required": true, "type": "string", "x-example": "1766"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/category/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cat_id", "required": true, "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-category-goods": {"bodyParam": null, "bodyRequired": false, "id": "shein-category-goods", "method": "GET", "params": [{"description": "Numeric SHEIN category id", "in": "query", "name": "cat_id", "required": true, "type": "string", "x-example": "1727"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-20 (default 20)", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "SHEIN sort code: a non-negative integer. `0` is the default (recommended). Other codes are accepted and forwarded as-is; the full code-to-meaning mapping has not been live-verified yet (see the endpoint markdown), so callers relying on a specific ordering should confirm behavior empirically.", "in": "query", "name": "sort", "type": "string", "x-example": "0"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/category/goods", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cat_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "sort", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-category-nav": {"bodyParam": null, "bodyRequired": false, "id": "shein-category-nav", "method": "GET", "params": [{"description": "Numeric SHEIN category id", "in": "query", "name": "cat_id", "required": true, "type": "string", "x-example": "1766"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/category/nav", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "cat_id", "required": true, "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-countries": {"bodyParam": null, "bodyRequired": false, "id": "shein-countries", "method": "GET", "params": [], "path": "/shein/countries", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-deals-products": {"bodyParam": null, "bodyRequired": false, "id": "shein-deals-products", "method": "GET", "params": [{"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Products per page, 1-20 (default 10)", "in": "query", "name": "page_size", "type": "integer", "x-example": 10}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/deals/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-deals-tabs": {"bodyParam": null, "bodyRequired": false, "id": "shein-deals-tabs", "method": "GET", "params": [], "path": "/shein/deals/tabs", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-products-aggregation-filters": {"bodyParam": null, "bodyRequired": false, "id": "shein-products-aggregation-filters", "method": "POST", "params": [{"description": "Free-text search query", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "dress"}, {"description": "Numeric SHEIN category id, narrows the facets", "in": "query", "name": "cat_id", "type": "string", "x-example": "12476"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/products/aggregation-filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "required": true, "type": "string"}, {"in": "query", "name": "cat_id", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-products-detail": {"bodyParam": null, "bodyRequired": false, "id": "shein-products-detail", "method": "GET", "params": [{"description": "Numeric SHEIN goods id (from a search result's goods_id)", "in": "query", "name": "goods_id", "required": true, "type": "string", "x-example": "163003837"}, {"description": "SHEIN goods serial number (accepted but currently ignored)", "in": "query", "name": "goods_sn", "type": "string", "x-example": "sz25081193234595996"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/products/detail", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "goods_id", "required": true, "type": "string"}, {"in": "query", "name": "goods_sn", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-products-search": {"bodyParam": null, "bodyRequired": false, "id": "shein-products-search", "method": "POST", "params": [{"description": "Free-text search query", "in": "query", "name": "keyword", "required": true, "type": "string", "x-example": "dress"}, {"description": "1-based page number", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Results per page, 1-20 (default 20)", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "SHEIN sort code: a non-negative integer. `0` is the default (recommended). Other codes are accepted and forwarded as-is; the full code-to-meaning mapping has not been live-verified yet (see the endpoint markdown), so callers relying on a specific ordering should confirm behavior empirically.", "in": "query", "name": "sort", "type": "string", "x-example": "0"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/products/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "keyword", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "sort", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-search-autocomplete": {"bodyParam": null, "bodyRequired": false, "id": "shein-search-autocomplete", "method": "POST", "params": [{"description": "Partial search query", "in": "query", "name": "word", "required": true, "type": "string", "x-example": "dres"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/search/autocomplete", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "word", "required": true, "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-search-keywords": {"bodyParam": null, "bodyRequired": false, "id": "shein-search-keywords", "method": "POST", "params": [{"description": "Keyword scene: 1-64 letters, digits or underscores. Only trendStoreChannel is verified.", "in": "query", "name": "scene", "type": "string", "x-example": "trendStoreChannel"}, {"description": "Keyword type: a 1-3 digit number. Only 1 is verified.", "in": "query", "name": "word_type", "type": "string", "x-example": "1"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/search/keywords", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "scene", "type": "string"}, {"in": "query", "name": "word_type", "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-store": {"bodyParam": null, "bodyRequired": false, "id": "shein-store", "method": "GET", "params": [{"description": "Numeric SHEIN store code, as returned in product cards", "in": "query", "name": "store_code", "required": true, "type": "string", "x-example": "1813776918"}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/store", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_code", "required": true, "type": "string"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-store-products": {"bodyParam": null, "bodyRequired": false, "id": "shein-store-products", "method": "GET", "params": [{"description": "Numeric SHEIN store code", "in": "query", "name": "store_code", "required": true, "type": "string", "x-example": "1813776918"}, {"description": "Numeric store category id from /shein/store", "in": "query", "name": "category_id", "required": true, "type": "string", "x-example": "1766"}, {"description": "1-based page number (default 1)", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Products per page, 1-20 (default 20)", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "Storefront country, an ISO 3166-1 alpha-2 code listed by GET /shein/countries (case-insensitive). Prices, currency, catalogue and stock follow that country's SHEIN storefront; omit for the default Hong Kong storefront (HKD). Unsupported codes return 400.", "enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string", "x-example": "SA"}], "path": "/shein/store/products", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "store_code", "required": true, "type": "string"}, {"in": "query", "name": "category_id", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "shein-trending-categories": {"bodyParam": null, "bodyRequired": false, "id": "shein-trending-categories", "method": "GET", "params": [], "path": "/shein/trending/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "shein-trending-filters": {"bodyParam": null, "bodyRequired": false, "id": "shein-trending-filters", "method": "GET", "params": [], "path": "/shein/trending/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["shein-brands", "shein-categories", "shein-category-filters", "shein-category-goods", "shein-category-nav", "shein-countries", "shein-deals-products", "shein-deals-tabs", "shein-products-aggregation-filters", "shein-products-detail", "shein-products-search", "shein-search-autocomplete", "shein-search-keywords", "shein-store", "shein-store-products", "shein-trending-categories", "shein-trending-filters"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-shein-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('brands') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-brands', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-categories', params, response_type: response_type)
      end
      define_method('category_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-category-filters', params, response_type: response_type)
      end
      define_method('category_goods') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-category-goods', params, response_type: response_type)
      end
      define_method('category_nav') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-category-nav', params, response_type: response_type)
      end
      define_method('countries') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-countries', params, response_type: response_type)
      end
      define_method('deals_products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-deals-products', params, response_type: response_type)
      end
      define_method('deals_tabs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-deals-tabs', params, response_type: response_type)
      end
      define_method('products_aggregation_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-products-aggregation-filters', params, response_type: response_type)
      end
      define_method('products_detail') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-products-detail', params, response_type: response_type)
      end
      define_method('products_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-products-search', params, response_type: response_type)
      end
      define_method('search_autocomplete') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-search-autocomplete', params, response_type: response_type)
      end
      define_method('search_keywords') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-search-keywords', params, response_type: response_type)
      end
      define_method('store') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-store', params, response_type: response_type)
      end
      define_method('store_products') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-store-products', params, response_type: response_type)
      end
      define_method('trending_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-trending-categories', params, response_type: response_type)
      end
      define_method('trending_filters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('shein-trending-filters', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
