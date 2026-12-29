# Crawlora Collectr JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| collectr | `collectr.filters` | `collectr-filters` | `GET /collectr/filters` | `kind` (query "categories" \| "filters" \| "sorts" \| "grades" \| "currencies") | `ApiKeyAuth` | `CollectrFiltersResponse` |  |
| collectr | `collectr.product` | `collectr-product` | `GET /collectr/product` | `id` (query number required) | `ApiKeyAuth` | `CollectrProductResponse` |  |
| collectr | `collectr.search` | `collectr-search` | `GET /collectr/search` | `q` (query string)<br>`category` (query number)<br>`type` (query "cards" \| "sealed")<br>`language` (query "en" \| "jp" \| "cn")<br>`set_id` (query number)<br>`min_value` (query number)<br>`max_value` (query number)<br>`sort` (query "price" \| "priceChange" \| "cardNumber" \| "productName" \| "dateAdded" \| "percentChange" \| "trendingToday")<br>`order` (query "asc" \| "desc")<br>`offset` (query number)<br>`stacked` (query boolean) | `ApiKeyAuth` | `CollectrSearchResponse` |  |
| collectr | `collectr.setAnalytics` | `collectr-set-analytics` | `GET /collectr/set-analytics` | `set_id` (query number required) | `ApiKeyAuth` | `CollectrSetAnalyticsResponse` |  |
| collectr | `collectr.sets` | `collectr-sets` | `GET /collectr/sets` | `category` (query number required)<br>`language` (query "en" \| "jp" \| "cn" \| "dex") | `ApiKeyAuth` | `CollectrSetsResponse` |  |
| collectr | `collectr.showcase` | `collectr-showcase` | `GET /collectr/showcase` | `profile` (query string required)<br>`q` (query string)<br>`category` (query string)<br>`type` (query "cards" \| "sealed")<br>`language` (query "en" \| "jp" \| "cn")<br>`grading` (query "graded" \| "ungraded")<br>`watchlist` (query boolean)<br>`min_value` (query number)<br>`max_value` (query number)<br>`collection` (query string)<br>`offset` (query number)<br>`stacked` (query boolean) | `ApiKeyAuth` | `CollectrShowcaseResponse` |  |
| collectr | `collectr.showcaseBanners` | `collectr-showcase-banners` | `GET /collectr/showcase-banners` | none | `ApiKeyAuth` | `CollectrShowcaseBannersResponse` |  |
| collectr | `collectr.showcaseCategories` | `collectr-showcase-categories` | `GET /collectr/showcase-categories` | none | `ApiKeyAuth` | `CollectrShowcaseCategoriesResponse` |  |
| collectr | `collectr.showcases` | `collectr-showcases` | `GET /collectr/showcases` | `limit` (query number)<br>`offset` (query number) | `ApiKeyAuth` | `CollectrShowcasesResponse` |  |
| collectr | `collectr.suggest` | `collectr-suggest` | `GET /collectr/suggest` | `q` (query string required)<br>`set_id` (query number) | `ApiKeyAuth` | `CollectrSuggestResponse` |  |
| collectr | `collectr.trending` | `collectr-trending` | `GET /collectr/trending` | none | `ApiKeyAuth` | `CollectrTrendingResponse` |  |
