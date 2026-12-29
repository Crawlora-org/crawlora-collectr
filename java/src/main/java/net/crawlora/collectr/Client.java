package net.crawlora.collectr;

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

/** Client for the Collectr endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 11;
    public static final List<String> OPERATION_IDS = List.of(
            "collectr-filters",
            "collectr-product",
            "collectr-search",
            "collectr-set-analytics",
            "collectr-sets",
            "collectr-showcase",
            "collectr-showcase-banners",
            "collectr-showcase-categories",
            "collectr-showcases",
            "collectr-suggest",
            "collectr-trending"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("collectr-filters", new Operation("collectr-filters", "GET", "/collectr/filters", Map.ofEntries(Map.entry("kind", new Param("kind", "query", false, "string", List.of("categories", "filters", "sorts", "grades", "currencies"), "csv"))), List.of("application/json")));
        operations.put("collectr-product", new Operation("collectr-product", "GET", "/collectr/product", Map.ofEntries(Map.entry("id", new Param("id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("collectr-search", new Operation("collectr-search", "GET", "/collectr/search", Map.ofEntries(Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "integer", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("cards", "sealed"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "jp", "cn"), "csv")), Map.entry("set_id", new Param("set_id", "query", false, "integer", List.of(), "csv")), Map.entry("min_value", new Param("min_value", "query", false, "number", List.of(), "csv")), Map.entry("max_value", new Param("max_value", "query", false, "number", List.of(), "csv")), Map.entry("sort", new Param("sort", "query", false, "string", List.of("price", "priceChange", "cardNumber", "productName", "dateAdded", "percentChange", "trendingToday"), "csv")), Map.entry("order", new Param("order", "query", false, "string", List.of("asc", "desc"), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("stacked", new Param("stacked", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("collectr-set-analytics", new Operation("collectr-set-analytics", "GET", "/collectr/set-analytics", Map.ofEntries(Map.entry("set_id", new Param("set_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("collectr-sets", new Operation("collectr-sets", "GET", "/collectr/sets", Map.ofEntries(Map.entry("category", new Param("category", "query", true, "integer", List.of(), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "jp", "cn", "dex"), "csv"))), List.of("application/json")));
        operations.put("collectr-showcase", new Operation("collectr-showcase", "GET", "/collectr/showcase", Map.ofEntries(Map.entry("profile", new Param("profile", "query", true, "string", List.of(), "csv")), Map.entry("q", new Param("q", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("type", new Param("type", "query", false, "string", List.of("cards", "sealed"), "csv")), Map.entry("language", new Param("language", "query", false, "string", List.of("en", "jp", "cn"), "csv")), Map.entry("grading", new Param("grading", "query", false, "string", List.of("graded", "ungraded"), "csv")), Map.entry("watchlist", new Param("watchlist", "query", false, "boolean", List.of(), "csv")), Map.entry("min_value", new Param("min_value", "query", false, "number", List.of(), "csv")), Map.entry("max_value", new Param("max_value", "query", false, "number", List.of(), "csv")), Map.entry("collection", new Param("collection", "query", false, "string", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv")), Map.entry("stacked", new Param("stacked", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("collectr-showcase-banners", new Operation("collectr-showcase-banners", "GET", "/collectr/showcase-banners", Map.of(), List.of("application/json")));
        operations.put("collectr-showcase-categories", new Operation("collectr-showcase-categories", "GET", "/collectr/showcase-categories", Map.of(), List.of("application/json")));
        operations.put("collectr-showcases", new Operation("collectr-showcases", "GET", "/collectr/showcases", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("offset", new Param("offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("collectr-suggest", new Operation("collectr-suggest", "GET", "/collectr/suggest", Map.ofEntries(Map.entry("q", new Param("q", "query", true, "string", List.of(), "csv")), Map.entry("set_id", new Param("set_id", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("collectr-trending", new Operation("collectr-trending", "GET", "/collectr/trending", Map.of(), List.of("application/json")));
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
        if (operation == null) throw new IllegalArgumentException("unknown Collectr operation: " + operationId);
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

    public Object filters(Map<String, ?> params) { return request("collectr-filters", params); }
    public Object product(Map<String, ?> params) { return request("collectr-product", params); }
    public Object search(Map<String, ?> params) { return request("collectr-search", params); }
    public Object setAnalytics(Map<String, ?> params) { return request("collectr-set-analytics", params); }
    public Object sets(Map<String, ?> params) { return request("collectr-sets", params); }
    public Object showcase(Map<String, ?> params) { return request("collectr-showcase", params); }
    public Object showcaseBanners(Map<String, ?> params) { return request("collectr-showcase-banners", params); }
    public Object showcaseCategories(Map<String, ?> params) { return request("collectr-showcase-categories", params); }
    public Object showcases(Map<String, ?> params) { return request("collectr-showcases", params); }
    public Object suggest(Map<String, ?> params) { return request("collectr-suggest", params); }
    public Object trending(Map<String, ?> params) { return request("collectr-trending", params); }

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
