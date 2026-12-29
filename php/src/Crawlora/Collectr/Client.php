<?php

declare(strict_types=1);

namespace Crawlora\Collectr;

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

    public const PLATFORM = 'collectr';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 11;
    public const OPERATION_IDS = ["collectr-filters", "collectr-product", "collectr-search", "collectr-set-analytics", "collectr-sets", "collectr-showcase", "collectr-showcase-banners", "collectr-showcase-categories", "collectr-showcases", "collectr-suggest", "collectr-trending"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"collectr-filters": {"bodyParam": null, "bodyRequired": false, "id": "collectr-filters", "method": "GET", "params": [{"description": "Which list; defaults to categories", "enum": ["categories", "filters", "sorts", "grades", "currencies"], "in": "query", "name": "kind", "type": "string"}], "path": "/collectr/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["categories", "filters", "sorts", "grades", "currencies"], "in": "query", "name": "kind", "type": "string"}], "security": ["ApiKeyAuth"]}, "collectr-product": {"bodyParam": null, "bodyRequired": false, "id": "collectr-product", "method": "GET", "params": [{"description": "Collectr product id from /collectr/search", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 714372}], "path": "/collectr/product", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "collectr-search": {"bodyParam": null, "bodyRequired": false, "id": "collectr-search", "method": "GET", "params": [{"description": "Search text, up to 100 characters", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Game or category id from /collectr/filters (kind categories), for example 3 Pokemon, 1 Magic: The Gathering, 2 YuGiOh, 68 One Piece", "in": "query", "name": "category", "type": "integer", "x-example": 3}, {"description": "Cards only or sealed products only", "enum": ["cards", "sealed"], "in": "query", "name": "type", "type": "string"}, {"description": "Printing language", "enum": ["en", "jp", "cn"], "in": "query", "name": "language", "type": "string"}, {"description": "Set id from /collectr/sets", "in": "query", "name": "set_id", "type": "integer", "x-example": 24837}, {"description": "Minimum market price in US dollars, inclusive", "in": "query", "name": "min_value", "type": "number", "x-example": 10}, {"description": "Maximum market price in US dollars, inclusive", "in": "query", "name": "max_value", "type": "number", "x-example": 500}, {"description": "Sort field; without it Collectr uses its relevance order", "enum": ["price", "priceChange", "cardNumber", "productName", "dateAdded", "percentChange", "trendingToday"], "in": "query", "name": "sort", "type": "string"}, {"description": "Sort direction, needs sort; defaults to asc", "enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"description": "Results to skip; the page size is fixed at 30 and Collectr pages at most 510 results per query", "in": "query", "name": "offset", "type": "integer", "x-example": 0}, {"description": "One row per product with every printing in variants, instead of one row per printing", "in": "query", "name": "stacked", "type": "boolean", "x-example": false}], "path": "/collectr/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category", "type": "integer"}, {"enum": ["cards", "sealed"], "in": "query", "name": "type", "type": "string"}, {"enum": ["en", "jp", "cn"], "in": "query", "name": "language", "type": "string"}, {"in": "query", "name": "set_id", "type": "integer"}, {"in": "query", "name": "min_value", "type": "number"}, {"in": "query", "name": "max_value", "type": "number"}, {"enum": ["price", "priceChange", "cardNumber", "productName", "dateAdded", "percentChange", "trendingToday"], "in": "query", "name": "sort", "type": "string"}, {"enum": ["asc", "desc"], "in": "query", "name": "order", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "stacked", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "collectr-set-analytics": {"bodyParam": null, "bodyRequired": false, "id": "collectr-set-analytics", "method": "GET", "params": [{"description": "Set id from /collectr/sets", "in": "query", "name": "set_id", "required": true, "type": "integer", "x-example": 24837}], "path": "/collectr/set-analytics", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "set_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "collectr-sets": {"bodyParam": null, "bodyRequired": false, "id": "collectr-sets", "method": "GET", "params": [{"description": "Game id from /collectr/filters (kind categories), for example 3 Pokemon", "in": "query", "name": "category", "required": true, "type": "integer", "x-example": 3}, {"description": "Set language; dex is Pokemon only. Defaults to en", "enum": ["en", "jp", "cn", "dex"], "in": "query", "name": "language", "type": "string"}], "path": "/collectr/sets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "integer"}, {"enum": ["en", "jp", "cn", "dex"], "in": "query", "name": "language", "type": "string"}], "security": ["ApiKeyAuth"]}, "collectr-showcase": {"bodyParam": null, "bodyRequired": false, "id": "collectr-showcase", "method": "GET", "params": [{"description": "Showcase handle (with or without @) or reference id from /collectr/showcases", "in": "query", "name": "profile", "required": true, "type": "string", "x-example": "aokiscardhouse"}, {"description": "Search the holdings by name", "in": "query", "name": "q", "type": "string", "x-example": "charizard"}, {"description": "Game ids from /collectr/showcase-categories, comma separated; holdings of any of them are kept", "in": "query", "name": "category", "type": "string", "x-example": "3,1"}, {"description": "Product type", "enum": ["cards", "sealed"], "in": "query", "name": "type", "type": "string"}, {"description": "Card language", "enum": ["en", "jp", "cn"], "in": "query", "name": "language", "type": "string"}, {"description": "Graded or ungraded holdings", "enum": ["graded", "ungraded"], "in": "query", "name": "grading", "type": "string"}, {"description": "Only products on the showcase owner's watchlist", "in": "query", "name": "watchlist", "type": "boolean", "x-example": false}, {"description": "Lowest market price in US dollars", "in": "query", "name": "min_value", "type": "number", "x-example": 100}, {"description": "Highest market price in US dollars", "in": "query", "name": "max_value", "type": "number", "x-example": 1000}, {"description": "Collection id from the showcase's collections list", "in": "query", "name": "collection", "type": "string", "x-example": "b0a869d0-132e-4f3e-aede-cda0eab17ee3"}, {"description": "Holdings to skip; the page size is fixed at 30", "in": "query", "name": "offset", "type": "integer", "x-example": 0}, {"description": "One row per product instead of one per printing", "in": "query", "name": "stacked", "type": "boolean", "x-example": false}], "path": "/collectr/showcase", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "profile", "required": true, "type": "string"}, {"in": "query", "name": "q", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["cards", "sealed"], "in": "query", "name": "type", "type": "string"}, {"enum": ["en", "jp", "cn"], "in": "query", "name": "language", "type": "string"}, {"enum": ["graded", "ungraded"], "in": "query", "name": "grading", "type": "string"}, {"in": "query", "name": "watchlist", "type": "boolean"}, {"in": "query", "name": "min_value", "type": "number"}, {"in": "query", "name": "max_value", "type": "number"}, {"in": "query", "name": "collection", "type": "string"}, {"in": "query", "name": "offset", "type": "integer"}, {"in": "query", "name": "stacked", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "collectr-showcase-banners": {"bodyParam": null, "bodyRequired": false, "id": "collectr-showcase-banners", "method": "GET", "params": [], "path": "/collectr/showcase-banners", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "collectr-showcase-categories": {"bodyParam": null, "bodyRequired": false, "id": "collectr-showcase-categories", "method": "GET", "params": [], "path": "/collectr/showcase-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "collectr-showcases": {"bodyParam": null, "bodyRequired": false, "id": "collectr-showcases", "method": "GET", "params": [{"description": "Showcases to ask for, 1 to 500; default 30", "in": "query", "name": "limit", "type": "integer", "x-example": 30}, {"description": "Showcases to skip from the start of the ranking", "in": "query", "name": "offset", "type": "integer", "x-example": 0}], "path": "/collectr/showcases", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "collectr-suggest": {"bodyParam": null, "bodyRequired": false, "id": "collectr-suggest", "method": "GET", "params": [{"description": "Text typed so far, up to 100 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "pika"}, {"description": "Limit the suggestions to one set id from /collectr/sets", "in": "query", "name": "set_id", "type": "integer", "x-example": 24837}], "path": "/collectr/suggest", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}, {"in": "query", "name": "set_id", "type": "integer"}], "security": ["ApiKeyAuth"]}, "collectr-trending": {"bodyParam": null, "bodyRequired": false, "id": "collectr-trending", "method": "GET", "params": [], "path": "/collectr/trending", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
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
            'User-Agent: crawlora-collectr-php/0.1.0',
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

    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-filters", $params, $responseType);
    }
    public function product(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-product", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-search", $params, $responseType);
    }
    public function set_analytics(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-set-analytics", $params, $responseType);
    }
    public function sets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-sets", $params, $responseType);
    }
    public function showcase(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-showcase", $params, $responseType);
    }
    public function showcase_banners(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-showcase-banners", $params, $responseType);
    }
    public function showcase_categories(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-showcase-categories", $params, $responseType);
    }
    public function showcases(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-showcases", $params, $responseType);
    }
    public function suggest(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-suggest", $params, $responseType);
    }
    public function trending(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("collectr-trending", $params, $responseType);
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
