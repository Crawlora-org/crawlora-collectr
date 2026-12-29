# Crawlora Collectr Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `11`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| collectr | `collectr.filters` | `collectr-filters` | `GET /collectr/filters` | `kind` (query String enum{categories, filters, sorts, grades, currencies}) | `ApiKeyAuth` | `CollectrFiltersResponse` |  |
| collectr | `collectr.product` | `collectr-product` | `GET /collectr/product` | `id` (query i64 required) | `ApiKeyAuth` | `CollectrProductResponse` |  |
| collectr | `collectr.search` | `collectr-search` | `GET /collectr/search` | `q` (query String)<br>`category` (query i64)<br>`type` (query String enum{cards, sealed})<br>`language` (query String enum{en, jp, cn})<br>`set_id` (query i64)<br>`min_value` (query f64)<br>`max_value` (query f64)<br>`sort` (query String enum{price, priceChange, cardNumber, productName, dateAdded, percentChange, trendingToday})<br>`order` (query String enum{asc, desc})<br>`offset` (query i64)<br>`stacked` (query bool) | `ApiKeyAuth` | `CollectrSearchResponse` |  |
| collectr | `collectr.set_analytics` | `collectr-set-analytics` | `GET /collectr/set-analytics` | `set_id` (query i64 required) | `ApiKeyAuth` | `CollectrSetAnalyticsResponse` |  |
| collectr | `collectr.sets` | `collectr-sets` | `GET /collectr/sets` | `category` (query i64 required)<br>`language` (query String enum{en, jp, cn, dex}) | `ApiKeyAuth` | `CollectrSetsResponse` |  |
| collectr | `collectr.showcase` | `collectr-showcase` | `GET /collectr/showcase` | `profile` (query String required)<br>`q` (query String)<br>`category` (query String)<br>`type` (query String enum{cards, sealed})<br>`language` (query String enum{en, jp, cn})<br>`grading` (query String enum{graded, ungraded})<br>`watchlist` (query bool)<br>`min_value` (query f64)<br>`max_value` (query f64)<br>`collection` (query String)<br>`offset` (query i64)<br>`stacked` (query bool) | `ApiKeyAuth` | `CollectrShowcaseResponse` |  |
| collectr | `collectr.showcase_banners` | `collectr-showcase-banners` | `GET /collectr/showcase-banners` | none | `ApiKeyAuth` | `CollectrShowcaseBannersResponse` |  |
| collectr | `collectr.showcase_categories` | `collectr-showcase-categories` | `GET /collectr/showcase-categories` | none | `ApiKeyAuth` | `CollectrShowcaseCategoriesResponse` |  |
| collectr | `collectr.showcases` | `collectr-showcases` | `GET /collectr/showcases` | `limit` (query i64)<br>`offset` (query i64) | `ApiKeyAuth` | `CollectrShowcasesResponse` |  |
| collectr | `collectr.suggest` | `collectr-suggest` | `GET /collectr/suggest` | `q` (query String required)<br>`set_id` (query i64) | `ApiKeyAuth` | `CollectrSuggestResponse` |  |
| collectr | `collectr.trending` | `collectr-trending` | `GET /collectr/trending` | none | `ApiKeyAuth` | `CollectrTrendingResponse` |  |
