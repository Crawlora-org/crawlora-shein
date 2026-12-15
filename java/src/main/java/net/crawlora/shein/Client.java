package net.crawlora.shein;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the SHEIN endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 17;
    public static final List<String> OPERATION_IDS = List.of(
            "shein-brands",
            "shein-categories",
            "shein-category-filters",
            "shein-category-goods",
            "shein-category-nav",
            "shein-countries",
            "shein-deals-products",
            "shein-deals-tabs",
            "shein-products-aggregation-filters",
            "shein-products-detail",
            "shein-products-search",
            "shein-search-autocomplete",
            "shein-search-keywords",
            "shein-store",
            "shein-store-products",
            "shein-trending-categories",
            "shein-trending-filters"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("shein-brands", new Operation("shein-brands", "GET", "/shein/brands", Map.of(), List.of("application/json")));
        operations.put("shein-categories", new Operation("shein-categories", "GET", "/shein/categories", Map.of(), List.of("application/json")));
        operations.put("shein-category-filters", new Operation("shein-category-filters", "GET", "/shein/category/filters", Map.ofEntries(Map.entry("cat_id", new Param("cat_id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-category-goods", new Operation("shein-category-goods", "GET", "/shein/category/goods", Map.ofEntries(Map.entry("cat_id", new Param("cat_id", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-category-nav", new Operation("shein-category-nav", "GET", "/shein/category/nav", Map.ofEntries(Map.entry("cat_id", new Param("cat_id", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-countries", new Operation("shein-countries", "GET", "/shein/countries", Map.of(), List.of("application/json")));
        operations.put("shein-deals-products", new Operation("shein-deals-products", "GET", "/shein/deals/products", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-deals-tabs", new Operation("shein-deals-tabs", "GET", "/shein/deals/tabs", Map.of(), List.of("application/json")));
        operations.put("shein-products-aggregation-filters", new Operation("shein-products-aggregation-filters", "POST", "/shein/products/aggregation-filters", Map.ofEntries(Map.entry("keyword", new Param("keyword", "query", true, "string", List.of(), "csv")), Map.entry("cat_id", new Param("cat_id", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-products-detail", new Operation("shein-products-detail", "GET", "/shein/products/detail", Map.ofEntries(Map.entry("goods_id", new Param("goods_id", "query", true, "string", List.of(), "csv")), Map.entry("goods_sn", new Param("goods_sn", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-products-search", new Operation("shein-products-search", "POST", "/shein/products/search", Map.ofEntries(Map.entry("keyword", new Param("keyword", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-search-autocomplete", new Operation("shein-search-autocomplete", "POST", "/shein/search/autocomplete", Map.ofEntries(Map.entry("word", new Param("word", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-search-keywords", new Operation("shein-search-keywords", "POST", "/shein/search/keywords", Map.ofEntries(Map.entry("scene", new Param("scene", "query", false, "string", List.of(), "csv")), Map.entry("word_type", new Param("word_type", "query", false, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-store", new Operation("shein-store", "GET", "/shein/store", Map.ofEntries(Map.entry("store_code", new Param("store_code", "query", true, "string", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-store-products", new Operation("shein-store-products", "GET", "/shein/store/products", Map.ofEntries(Map.entry("store_code", new Param("store_code", "query", true, "string", List.of(), "csv")), Map.entry("category_id", new Param("category_id", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("country", new Param("country", "query", false, "string", List.of("AD", "AE", "AL", "AM", "AO", "AR", "AT", "AU", "BA", "BE", "BG", "BH", "BR", "BY", "CA", "CH", "CL", "CO", "CR", "CY", "CZ", "DE", "DK", "DO", "DZ", "EC", "EE", "EG", "ES", "FI", "FR", "GB", "GE", "GH", "GR", "GT", "GY", "HK", "HR", "HU", "ID", "IE", "IL", "IS", "IT", "JO", "JP", "KR", "KW", "KZ", "LB", "LI", "LT", "LU", "LV", "MA", "MC", "MD", "ME", "MK", "MN", "MT", "MX", "MY", "NG", "NL", "NO", "NZ", "OM", "PE", "PH", "PK", "PL", "PR", "PT", "QA", "RO", "RS", "RU", "SA", "SE", "SG", "SI", "SK", "SM", "TH", "TR", "TT", "TW", "UA", "US", "UY", "VA", "VN", "ZA", "ZM"), "csv"))), List.of("application/json")));
        operations.put("shein-trending-categories", new Operation("shein-trending-categories", "GET", "/shein/trending/categories", Map.of(), List.of("application/json")));
        operations.put("shein-trending-filters", new Operation("shein-trending-filters", "GET", "/shein/trending/filters", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown SHEIN operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object brands(Map<String, ?> params) { return request("shein-brands", params); }
    public Object categories(Map<String, ?> params) { return request("shein-categories", params); }
    public Object categoryFilters(Map<String, ?> params) { return request("shein-category-filters", params); }
    public Object categoryGoods(Map<String, ?> params) { return request("shein-category-goods", params); }
    public Object categoryNav(Map<String, ?> params) { return request("shein-category-nav", params); }
    public Object countries(Map<String, ?> params) { return request("shein-countries", params); }
    public Object dealsProducts(Map<String, ?> params) { return request("shein-deals-products", params); }
    public Object dealsTabs(Map<String, ?> params) { return request("shein-deals-tabs", params); }
    public Object productsAggregationFilters(Map<String, ?> params) { return request("shein-products-aggregation-filters", params); }
    public Object productsDetail(Map<String, ?> params) { return request("shein-products-detail", params); }
    public Object productsSearch(Map<String, ?> params) { return request("shein-products-search", params); }
    public Object searchAutocomplete(Map<String, ?> params) { return request("shein-search-autocomplete", params); }
    public Object searchKeywords(Map<String, ?> params) { return request("shein-search-keywords", params); }
    public Object store(Map<String, ?> params) { return request("shein-store", params); }
    public Object storeProducts(Map<String, ?> params) { return request("shein-store-products", params); }
    public Object trendingCategories(Map<String, ?> params) { return request("shein-trending-categories", params); }
    public Object trendingFilters(Map<String, ?> params) { return request("shein-trending-filters", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
