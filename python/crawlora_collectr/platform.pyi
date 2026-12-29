from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelCollectrTrendingResponseDoc = TypedDict('ModelCollectrTrendingResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrTrendingResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrTrendingResponse = TypedDict('ModelCollectrTrendingResponse', {
    'count': NotRequired[int],
    'extra': NotRequired[dict[str, Any]],
    'products': NotRequired[list[ModelCollectrTrendingProduct]],
}, total=False)

ModelCollectrTrendingProduct = TypedDict('ModelCollectrTrendingProduct', {
    'hits': NotRequired[int],
    'product_id': NotRequired[int],
}, total=False)

ModelCollectrSuggestResponseDoc = TypedDict('ModelCollectrSuggestResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrSuggestResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrSuggestResponse = TypedDict('ModelCollectrSuggestResponse', {
    'count': NotRequired[int],
    'extra': NotRequired[dict[str, Any]],
    'query': NotRequired[str],
    'suggestions': NotRequired[list[ModelCollectrSuggestion]],
}, total=False)

ModelCollectrSuggestion = TypedDict('ModelCollectrSuggestion', {
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'image_url': NotRequired[str],
    'is_card': NotRequired[bool],
    'name': NotRequired[str],
    'product_id': NotRequired[int],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
}, total=False)

ModelCollectrShowcasesResponseDoc = TypedDict('ModelCollectrShowcasesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrShowcasesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrShowcasesResponse = TypedDict('ModelCollectrShowcasesResponse', {
    'count': NotRequired[int],
    'extra': NotRequired[dict[str, Any]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
    'showcases': NotRequired[list[ModelCollectrShowcaseSummary]],
}, total=False)

ModelCollectrShowcaseSummary = TypedDict('ModelCollectrShowcaseSummary', {
    'categories': NotRequired[list[str]],
    'display_name': NotRequired[str],
    'handle': NotRequired[str],
    'image_1_url': NotRequired[str],
    'image_2_url': NotRequired[str],
    'image_3_url': NotRequired[str],
    'profile_photo_url': NotRequired[str],
    'reference_id': NotRequired[str],
    'total_value': NotRequired[float],
    'verified': NotRequired[bool],
}, total=False)

ModelCollectrShowcaseCategoriesResponseDoc = TypedDict('ModelCollectrShowcaseCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrShowcaseCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrShowcaseCategoriesResponse = TypedDict('ModelCollectrShowcaseCategoriesResponse', {
    'categories': NotRequired[list[ModelCollectrShowcaseCategory]],
    'count': NotRequired[int],
    'extra': NotRequired[dict[str, Any]],
}, total=False)

ModelCollectrShowcaseCategory = TypedDict('ModelCollectrShowcaseCategory', {
    'category_id': NotRequired[int],
    'category_name': NotRequired[str],
    'image_url': NotRequired[str],
}, total=False)

ModelCollectrShowcaseBannersResponseDoc = TypedDict('ModelCollectrShowcaseBannersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrShowcaseBannersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrShowcaseBannersResponse = TypedDict('ModelCollectrShowcaseBannersResponse', {
    'banners': NotRequired[list[ModelCollectrShowcaseBanner]],
    'count': NotRequired[int],
    'extra': NotRequired[dict[str, Any]],
}, total=False)

ModelCollectrShowcaseBanner = TypedDict('ModelCollectrShowcaseBanner', {
    'image_url': NotRequired[str],
    'link_url': NotRequired[str],
}, total=False)

ModelCollectrShowcaseResponseDoc = TypedDict('ModelCollectrShowcaseResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrShowcaseResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrShowcaseResponse = TypedDict('ModelCollectrShowcaseResponse', {
    'badges': NotRequired[list[dict[str, Any]]],
    'collections': NotRequired[list[ModelCollectrShowcaseCollection]],
    'count': NotRequired[int],
    'display_name': NotRequired[str],
    'extra': NotRequired[dict[str, Any]],
    'handle': NotRequired[str],
    'holdings': NotRequired[list[ModelCollectrShowcaseHolding]],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'portfolio_value': NotRequired[list[ModelCollectrShowcaseValuePoint]],
    'profile': NotRequired[str],
    'profile_background': NotRequired[dict[str, Any]],
    'profile_photo_url': NotRequired[str],
    'showcase_enabled': NotRequired[bool],
    'social_profile': NotRequired[dict[str, Any]],
    'total_cards': NotRequired[int],
    'total_followers': NotRequired[int],
    'total_following': NotRequired[int],
    'total_graded': NotRequired[int],
    'total_posts': NotRequired[int],
    'total_sealed': NotRequired[int],
    'verified': NotRequired[bool],
}, total=False)

ModelCollectrShowcaseValuePoint = TypedDict('ModelCollectrShowcaseValuePoint', {
    'insertion_date': NotRequired[str],
    'price': NotRequired[float],
}, total=False)

ModelCollectrShowcaseHolding = TypedDict('ModelCollectrShowcaseHolding', {
    'card_condition': NotRequired[str],
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'category_id': NotRequired[int],
    'category_slug': NotRequired[str],
    'ebay_buy_link': NotRequired[str],
    'grade_company': NotRequired[str],
    'grade_id': NotRequired[int],
    'image_url': NotRequired[str],
    'is_card': NotRequired[bool],
    'is_owned': NotRequired[bool],
    'name': NotRequired[str],
    'price': NotRequired[float],
    'price_change': NotRequired[float],
    'price_change_percent': NotRequired[float],
    'price_override': NotRequired[str],
    'price_override_currency': NotRequired[str],
    'product_id': NotRequired[int],
    'product_sub_type': NotRequired[str],
    'quantity': NotRequired[int],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
    'set_id': NotRequired[int],
    'set_slug': NotRequired[str],
    'total_products_owned_count': NotRequired[int],
    'watchlist': NotRequired[bool],
}, total=False)

ModelCollectrShowcaseCollection = TypedDict('ModelCollectrShowcaseCollection', {
    'default': NotRequired[bool],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelCollectrSetsResponseDoc = TypedDict('ModelCollectrSetsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrSetsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrSetsResponse = TypedDict('ModelCollectrSetsResponse', {
    'category': NotRequired[str],
    'category_id': NotRequired[int],
    'count': NotRequired[int],
    'extra': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'language': NotRequired[str],
    'languages': NotRequired[list[ModelCollectrSetLanguage]],
    'sets': NotRequired[list[ModelCollectrSetInfo]],
}, total=False)

ModelCollectrSetInfo = TypedDict('ModelCollectrSetInfo', {
    'card_count': NotRequired[int],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'order': NotRequired[int],
    'release_date': NotRequired[str],
    'set_id': NotRequired[int],
    'slug': NotRequired[str],
}, total=False)

ModelCollectrSetLanguage = TypedDict('ModelCollectrSetLanguage', {
    'code': NotRequired[str],
    'name': NotRequired[str],
    'order': NotRequired[int],
}, total=False)

ModelCollectrSetAnalyticsResponseDoc = TypedDict('ModelCollectrSetAnalyticsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrSetAnalyticsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrSetAnalyticsResponse = TypedDict('ModelCollectrSetAnalyticsResponse', {
    'chart_support_url': NotRequired[str],
    'chart_title': NotRequired[str],
    'extra': NotRequired[dict[str, Any]],
    'image_url': NotRequired[str],
    'market_movers': NotRequired[list[ModelCollectrSetProductRef]],
    'most_wishlisted': NotRequired[list[ModelCollectrSetProductRef]],
    'page_description': NotRequired[str],
    'price_distribution': NotRequired[list[ModelCollectrPriceBand]],
    'rarities': NotRequired[list[ModelCollectrCountByName]],
    'sales_volume': NotRequired[list[ModelCollectrWeeklyShare]],
    'set_id': NotRequired[int],
    'value_history': NotRequired[list[ModelCollectrSetValuePoint]],
    'variants': NotRequired[list[ModelCollectrCountByName]],
    'volatility_description': NotRequired[str],
    'volatility_score': NotRequired[float],
}, total=False)

ModelCollectrCountByName = TypedDict('ModelCollectrCountByName', {
    'count': NotRequired[int],
    'name': NotRequired[str],
}, total=False)

ModelCollectrSetValuePoint = TypedDict('ModelCollectrSetValuePoint', {
    'date': NotRequired[str],
    'value': NotRequired[float],
}, total=False)

ModelCollectrWeeklyShare = TypedDict('ModelCollectrWeeklyShare', {
    'percentage_of_sales': NotRequired[float],
    'week': NotRequired[str],
}, total=False)

ModelCollectrPriceBand = TypedDict('ModelCollectrPriceBand', {
    'count': NotRequired[int],
    'max': NotRequired[float],
    'min': NotRequired[float],
}, total=False)

ModelCollectrSetProductRef = TypedDict('ModelCollectrSetProductRef', {
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'category_id': NotRequired[int],
    'image_url': NotRequired[str],
    'is_card': NotRequired[bool],
    'name': NotRequired[str],
    'previous_price': NotRequired[float],
    'price': NotRequired[float],
    'price_change': NotRequired[float],
    'price_change_percent': NotRequired[float],
    'product_id': NotRequired[int],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
    'wishlists': NotRequired[int],
}, total=False)

ModelCollectrSearchResponseDoc = TypedDict('ModelCollectrSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrSearchResponse = TypedDict('ModelCollectrSearchResponse', {
    'count': NotRequired[int],
    'extra': NotRequired[dict[str, Any]],
    'items': NotRequired[list[ModelCollectrSearchItem]],
    'next_offset': NotRequired[int],
    'offset': NotRequired[int],
    'query': NotRequired[str],
    'set': NotRequired[ModelCollectrSearchSet],
}, total=False)

ModelCollectrSearchSet = TypedDict('ModelCollectrSearchSet', {
    'abbreviation': NotRequired[str],
    'card_count': NotRequired[int],
    'category': NotRequired[str],
    'category_image_url': NotRequired[str],
    'has_analytics': NotRequired[bool],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'order': NotRequired[int],
    'release_date': NotRequired[str],
    'set_id': NotRequired[int],
    'slug': NotRequired[str],
}, total=False)

ModelCollectrSearchItem = TypedDict('ModelCollectrSearchItem', {
    'card_number': NotRequired[str],
    'category': NotRequired[str],
    'category_id': NotRequired[int],
    'category_slug': NotRequired[str],
    'image_url': NotRequired[str],
    'is_card': NotRequired[bool],
    'name': NotRequired[str],
    'previous_price': NotRequired[float],
    'price': NotRequired[float],
    'price_change': NotRequired[float],
    'price_change_percent': NotRequired[float],
    'product_id': NotRequired[int],
    'product_sub_type': NotRequired[str],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
    'set_id': NotRequired[int],
    'set_slug': NotRequired[str],
    'variants': NotRequired[list[ModelCollectrGradeVariant]],
}, total=False)

ModelCollectrGradeVariant = TypedDict('ModelCollectrGradeVariant', {
    'grade_id': NotRequired[int],
    'product_sub_type': NotRequired[str],
}, total=False)

ModelCollectrProductResponseDoc = TypedDict('ModelCollectrProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrProductResponse = TypedDict('ModelCollectrProductResponse', {
    'extra': NotRequired[dict[str, Any]],
    'product': NotRequired[ModelCollectrProduct],
}, total=False)

ModelCollectrProduct = TypedDict('ModelCollectrProduct', {
    'added_at': NotRequired[str],
    'card_number': NotRequired[str],
    'cardmarket_url': NotRequired[str],
    'cards_in_set': NotRequired[int],
    'category': NotRequired[str],
    'category_id': NotRequired[int],
    'category_slug': NotRequired[str],
    'description': NotRequired[str],
    'ebay_scrape_flag': NotRequired[bool],
    'external_ids': NotRequired[dict[str, Any]],
    'graded_prices': NotRequired[list[ModelCollectrSubTypePrice]],
    'image_url': NotRequired[str],
    'is_card': NotRequired[bool],
    'name': NotRequired[str],
    'population_history': NotRequired[list[dict[str, Any]]],
    'price': NotRequired[float],
    'price_change': NotRequired[float],
    'price_change_percent': NotRequired[float],
    'price_history': NotRequired[list[ModelCollectrPricePoint]],
    'product_id': NotRequired[int],
    'rarity': NotRequired[str],
    'set': NotRequired[str],
    'set_id': NotRequired[int],
    'set_slug': NotRequired[str],
    'show_graded_section': NotRequired[bool],
    'sold_listing_url': NotRequired[str],
    'sub_type_images': NotRequired[dict[str, str]],
    'sub_types': NotRequired[list[str]],
    'tcgplayer_url': NotRequired[str],
    'trade_value_percentage': NotRequired[float],
    'ungraded_prices': NotRequired[list[ModelCollectrSubTypePrice]],
}, total=False)

ModelCollectrSubTypePrice = TypedDict('ModelCollectrSubTypePrice', {
    'date': NotRequired[str],
    'grade_id': NotRequired[int],
    'price': NotRequired[float],
    'price_change': NotRequired[float],
    'price_change_percent': NotRequired[float],
    'product_sub_type': NotRequired[str],
}, total=False)

ModelCollectrPricePoint = TypedDict('ModelCollectrPricePoint', {
    'date': NotRequired[str],
    'grade_id': NotRequired[int],
    'price': NotRequired[float],
    'product_sub_type': NotRequired[str],
}, total=False)

ModelCollectrFiltersResponseDoc = TypedDict('ModelCollectrFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelCollectrFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelCollectrFiltersResponse = TypedDict('ModelCollectrFiltersResponse', {
    'categories': NotRequired[list[ModelCollectrCategory]],
    'currencies': NotRequired[list[ModelCollectrCurrency]],
    'extra': NotRequired[dict[str, Any]],
    'filter_groups': NotRequired[list[dict[str, Any]]],
    'graders': NotRequired[list[ModelCollectrGrader]],
    'grades': NotRequired[list[ModelCollectrGrade]],
    'kind': NotRequired[str],
    'languages': NotRequired[list[ModelCollectrOption]],
    'price_range': NotRequired[ModelCollectrPriceRangeFilter],
    'product_types': NotRequired[list[ModelCollectrOption]],
    'sets_languages': NotRequired[list[str]],
    'sort_orders': NotRequired[list[str]],
    'sorts': NotRequired[list[ModelCollectrSortOption]],
    'ungraded_grade_id': NotRequired[int],
}, total=False)

ModelCollectrSortOption = TypedDict('ModelCollectrSortOption', {
    'ascending_label': NotRequired[str],
    'descending_label': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'note': NotRequired[str],
}, total=False)

ModelCollectrOption = TypedDict('ModelCollectrOption', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelCollectrPriceRangeFilter = TypedDict('ModelCollectrPriceRangeFilter', {
    'currency': NotRequired[str],
    'note': NotRequired[str],
}, total=False)

ModelCollectrGrade = TypedDict('ModelCollectrGrade', {
    'grade_name': NotRequired[str],
    'grader': NotRequired[str],
    'hidden': NotRequired[bool],
    'id': NotRequired[int],
    'label': NotRequired[str],
    'ordering': NotRequired[int],
    'value': NotRequired[str],
}, total=False)

ModelCollectrGrader = TypedDict('ModelCollectrGrader', {
    'grade_count': NotRequired[int],
    'symbol': NotRequired[str],
}, total=False)

ModelCollectrCurrency = TypedDict('ModelCollectrCurrency', {
    'code': NotRequired[str],
    'name': NotRequired[str],
    'rate_per_usd': NotRequired[float],
    'symbol': NotRequired[str],
}, total=False)

ModelCollectrCategory = TypedDict('ModelCollectrCategory', {
    'has_sets': NotRequired[bool],
    'id': NotRequired[int],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

CollectrFiltersResponse = ModelCollectrFiltersResponseDoc
CollectrFiltersParams = TypedDict('CollectrFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'kind': NotRequired[Literal['categories', 'filters', 'sorts', 'grades', 'currencies']],
}, total=False)

CollectrProductResponse = ModelCollectrProductResponseDoc
CollectrProductParams = TypedDict('CollectrProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'id': Required[int],
}, total=False)

CollectrSearchResponse = ModelCollectrSearchResponseDoc
CollectrSearchParams = TypedDict('CollectrSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': NotRequired[str],
    'category': NotRequired[int],
    'type': NotRequired[Literal['cards', 'sealed']],
    'language': NotRequired[Literal['en', 'jp', 'cn']],
    'set_id': NotRequired[int],
    'min_value': NotRequired[float],
    'max_value': NotRequired[float],
    'sort': NotRequired[Literal['price', 'priceChange', 'cardNumber', 'productName', 'dateAdded', 'percentChange', 'trendingToday']],
    'order': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
    'stacked': NotRequired[bool],
}, total=False)

CollectrSetAnalyticsResponse = ModelCollectrSetAnalyticsResponseDoc
CollectrSetAnalyticsParams = TypedDict('CollectrSetAnalyticsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'set_id': Required[int],
}, total=False)

CollectrSetsResponse = ModelCollectrSetsResponseDoc
CollectrSetsParams = TypedDict('CollectrSetsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'category': Required[int],
    'language': NotRequired[Literal['en', 'jp', 'cn', 'dex']],
}, total=False)

CollectrShowcaseResponse = ModelCollectrShowcaseResponseDoc
CollectrShowcaseParams = TypedDict('CollectrShowcaseParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'profile': Required[str],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'type': NotRequired[Literal['cards', 'sealed']],
    'language': NotRequired[Literal['en', 'jp', 'cn']],
    'grading': NotRequired[Literal['graded', 'ungraded']],
    'watchlist': NotRequired[bool],
    'min_value': NotRequired[float],
    'max_value': NotRequired[float],
    'collection': NotRequired[str],
    'offset': NotRequired[int],
    'stacked': NotRequired[bool],
}, total=False)

CollectrShowcaseBannersResponse = ModelCollectrShowcaseBannersResponseDoc
CollectrShowcaseBannersParams = TypedDict('CollectrShowcaseBannersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CollectrShowcaseCategoriesResponse = ModelCollectrShowcaseCategoriesResponseDoc
CollectrShowcaseCategoriesParams = TypedDict('CollectrShowcaseCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

CollectrShowcasesResponse = ModelCollectrShowcasesResponseDoc
CollectrShowcasesParams = TypedDict('CollectrShowcasesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

CollectrSuggestResponse = ModelCollectrSuggestResponseDoc
CollectrSuggestParams = TypedDict('CollectrSuggestParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
    'set_id': NotRequired[int],
}, total=False)

CollectrTrendingResponse = ModelCollectrTrendingResponseDoc
CollectrTrendingParams = TypedDict('CollectrTrendingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class CollectrGroup:
    @overload
    def filters(self, **params: Unpack[CollectrFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[CollectrFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[CollectrFiltersDefaultParams]) -> CollectrFiltersResponse: ...
    @overload
    def product(self, **params: Unpack[CollectrProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[CollectrProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[CollectrProductDefaultParams]) -> CollectrProductResponse: ...
    @overload
    def search(self, **params: Unpack[CollectrSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CollectrSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CollectrSearchDefaultParams]) -> CollectrSearchResponse: ...
    @overload
    def set_analytics(self, **params: Unpack[CollectrSetAnalyticsStreamParams]) -> BinaryIO: ...
    @overload
    def set_analytics(self, **params: Unpack[CollectrSetAnalyticsTextResponseParams]) -> str: ...
    @overload
    def set_analytics(self, **params: Unpack[CollectrSetAnalyticsDefaultParams]) -> CollectrSetAnalyticsResponse: ...
    @overload
    def sets(self, **params: Unpack[CollectrSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[CollectrSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[CollectrSetsDefaultParams]) -> CollectrSetsResponse: ...
    @overload
    def showcase(self, **params: Unpack[CollectrShowcaseStreamParams]) -> BinaryIO: ...
    @overload
    def showcase(self, **params: Unpack[CollectrShowcaseTextResponseParams]) -> str: ...
    @overload
    def showcase(self, **params: Unpack[CollectrShowcaseDefaultParams]) -> CollectrShowcaseResponse: ...
    @overload
    def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersStreamParams]) -> BinaryIO: ...
    @overload
    def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersTextResponseParams]) -> str: ...
    @overload
    def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersDefaultParams]) -> CollectrShowcaseBannersResponse: ...
    @overload
    def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesTextResponseParams]) -> str: ...
    @overload
    def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesDefaultParams]) -> CollectrShowcaseCategoriesResponse: ...
    @overload
    def showcases(self, **params: Unpack[CollectrShowcasesStreamParams]) -> BinaryIO: ...
    @overload
    def showcases(self, **params: Unpack[CollectrShowcasesTextResponseParams]) -> str: ...
    @overload
    def showcases(self, **params: Unpack[CollectrShowcasesDefaultParams]) -> CollectrShowcasesResponse: ...
    @overload
    def suggest(self, **params: Unpack[CollectrSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[CollectrSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[CollectrSuggestDefaultParams]) -> CollectrSuggestResponse: ...
    @overload
    def trending(self, **params: Unpack[CollectrTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[CollectrTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[CollectrTrendingDefaultParams]) -> CollectrTrendingResponse: ...

OperationId = Literal[
    'collectr-filters',
    'collectr-product',
    'collectr-search',
    'collectr-set-analytics',
    'collectr-sets',
    'collectr-showcase',
    'collectr-showcase-banners',
    'collectr-showcase-categories',
    'collectr-showcases',
    'collectr-suggest',
    'collectr-trending',
]

class CrawloraClient:
    collectr: CollectrGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-filters'],
        params: CollectrFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-product'],
        params: CollectrProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-search'],
        params: CollectrSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-set-analytics'],
        params: CollectrSetAnalyticsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrSetAnalyticsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-sets'],
        params: CollectrSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrSetsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-showcase'],
        params: CollectrShowcaseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrShowcaseResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-showcase-banners'],
        params: CollectrShowcaseBannersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrShowcaseBannersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-showcase-categories'],
        params: CollectrShowcaseCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrShowcaseCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-showcases'],
        params: CollectrShowcasesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrShowcasesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-suggest'],
        params: CollectrSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrSuggestResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['collectr-trending'],
        params: CollectrTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrTrendingResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-filters'],
        params: CollectrFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-product'],
        params: CollectrProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-search'],
        params: CollectrSearchParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-set-analytics'],
        params: CollectrSetAnalyticsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrSetAnalyticsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-sets'],
        params: CollectrSetsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrSetsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-showcase'],
        params: CollectrShowcaseParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrShowcaseResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-showcase-banners'],
        params: CollectrShowcaseBannersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrShowcaseBannersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-showcase-categories'],
        params: CollectrShowcaseCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrShowcaseCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-showcases'],
        params: CollectrShowcasesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrShowcasesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-suggest'],
        params: CollectrSuggestParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrSuggestResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['collectr-trending'],
        params: CollectrTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> CollectrTrendingResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class CollectrClient(CrawloraClient):
    def __enter__(self) -> CollectrClient: ...
    @overload
    def filters(self, **params: Unpack[CollectrFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[CollectrFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[CollectrFiltersDefaultParams]) -> CollectrFiltersResponse: ...
    @overload
    def product(self, **params: Unpack[CollectrProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[CollectrProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[CollectrProductDefaultParams]) -> CollectrProductResponse: ...
    @overload
    def search(self, **params: Unpack[CollectrSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[CollectrSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[CollectrSearchDefaultParams]) -> CollectrSearchResponse: ...
    @overload
    def set_analytics(self, **params: Unpack[CollectrSetAnalyticsStreamParams]) -> BinaryIO: ...
    @overload
    def set_analytics(self, **params: Unpack[CollectrSetAnalyticsTextResponseParams]) -> str: ...
    @overload
    def set_analytics(self, **params: Unpack[CollectrSetAnalyticsDefaultParams]) -> CollectrSetAnalyticsResponse: ...
    @overload
    def sets(self, **params: Unpack[CollectrSetsStreamParams]) -> BinaryIO: ...
    @overload
    def sets(self, **params: Unpack[CollectrSetsTextResponseParams]) -> str: ...
    @overload
    def sets(self, **params: Unpack[CollectrSetsDefaultParams]) -> CollectrSetsResponse: ...
    @overload
    def showcase(self, **params: Unpack[CollectrShowcaseStreamParams]) -> BinaryIO: ...
    @overload
    def showcase(self, **params: Unpack[CollectrShowcaseTextResponseParams]) -> str: ...
    @overload
    def showcase(self, **params: Unpack[CollectrShowcaseDefaultParams]) -> CollectrShowcaseResponse: ...
    @overload
    def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersStreamParams]) -> BinaryIO: ...
    @overload
    def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersTextResponseParams]) -> str: ...
    @overload
    def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersDefaultParams]) -> CollectrShowcaseBannersResponse: ...
    @overload
    def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesTextResponseParams]) -> str: ...
    @overload
    def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesDefaultParams]) -> CollectrShowcaseCategoriesResponse: ...
    @overload
    def showcases(self, **params: Unpack[CollectrShowcasesStreamParams]) -> BinaryIO: ...
    @overload
    def showcases(self, **params: Unpack[CollectrShowcasesTextResponseParams]) -> str: ...
    @overload
    def showcases(self, **params: Unpack[CollectrShowcasesDefaultParams]) -> CollectrShowcasesResponse: ...
    @overload
    def suggest(self, **params: Unpack[CollectrSuggestStreamParams]) -> BinaryIO: ...
    @overload
    def suggest(self, **params: Unpack[CollectrSuggestTextResponseParams]) -> str: ...
    @overload
    def suggest(self, **params: Unpack[CollectrSuggestDefaultParams]) -> CollectrSuggestResponse: ...
    @overload
    def trending(self, **params: Unpack[CollectrTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def trending(self, **params: Unpack[CollectrTrendingTextResponseParams]) -> str: ...
    @overload
    def trending(self, **params: Unpack[CollectrTrendingDefaultParams]) -> CollectrTrendingResponse: ...

class AsyncCollectrClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncCollectrClient: ...
    collectr: _AsyncCollectrGroup
    @overload
    async def filters(self, **params: Unpack[CollectrFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[CollectrFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[CollectrFiltersDefaultParams]) -> CollectrFiltersResponse: ...
    @overload
    async def product(self, **params: Unpack[CollectrProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[CollectrProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[CollectrProductDefaultParams]) -> CollectrProductResponse: ...
    @overload
    async def search(self, **params: Unpack[CollectrSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CollectrSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CollectrSearchDefaultParams]) -> CollectrSearchResponse: ...
    @overload
    async def set_analytics(self, **params: Unpack[CollectrSetAnalyticsStreamParams]) -> BinaryIO: ...
    @overload
    async def set_analytics(self, **params: Unpack[CollectrSetAnalyticsTextResponseParams]) -> str: ...
    @overload
    async def set_analytics(self, **params: Unpack[CollectrSetAnalyticsDefaultParams]) -> CollectrSetAnalyticsResponse: ...
    @overload
    async def sets(self, **params: Unpack[CollectrSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[CollectrSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[CollectrSetsDefaultParams]) -> CollectrSetsResponse: ...
    @overload
    async def showcase(self, **params: Unpack[CollectrShowcaseStreamParams]) -> BinaryIO: ...
    @overload
    async def showcase(self, **params: Unpack[CollectrShowcaseTextResponseParams]) -> str: ...
    @overload
    async def showcase(self, **params: Unpack[CollectrShowcaseDefaultParams]) -> CollectrShowcaseResponse: ...
    @overload
    async def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersStreamParams]) -> BinaryIO: ...
    @overload
    async def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersTextResponseParams]) -> str: ...
    @overload
    async def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersDefaultParams]) -> CollectrShowcaseBannersResponse: ...
    @overload
    async def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesTextResponseParams]) -> str: ...
    @overload
    async def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesDefaultParams]) -> CollectrShowcaseCategoriesResponse: ...
    @overload
    async def showcases(self, **params: Unpack[CollectrShowcasesStreamParams]) -> BinaryIO: ...
    @overload
    async def showcases(self, **params: Unpack[CollectrShowcasesTextResponseParams]) -> str: ...
    @overload
    async def showcases(self, **params: Unpack[CollectrShowcasesDefaultParams]) -> CollectrShowcasesResponse: ...
    @overload
    async def suggest(self, **params: Unpack[CollectrSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[CollectrSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[CollectrSuggestDefaultParams]) -> CollectrSuggestResponse: ...
    @overload
    async def trending(self, **params: Unpack[CollectrTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[CollectrTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[CollectrTrendingDefaultParams]) -> CollectrTrendingResponse: ...

class _AsyncCollectrGroup:
    @overload
    async def filters(self, **params: Unpack[CollectrFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[CollectrFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[CollectrFiltersDefaultParams]) -> CollectrFiltersResponse: ...
    @overload
    async def product(self, **params: Unpack[CollectrProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[CollectrProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[CollectrProductDefaultParams]) -> CollectrProductResponse: ...
    @overload
    async def search(self, **params: Unpack[CollectrSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[CollectrSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[CollectrSearchDefaultParams]) -> CollectrSearchResponse: ...
    @overload
    async def set_analytics(self, **params: Unpack[CollectrSetAnalyticsStreamParams]) -> BinaryIO: ...
    @overload
    async def set_analytics(self, **params: Unpack[CollectrSetAnalyticsTextResponseParams]) -> str: ...
    @overload
    async def set_analytics(self, **params: Unpack[CollectrSetAnalyticsDefaultParams]) -> CollectrSetAnalyticsResponse: ...
    @overload
    async def sets(self, **params: Unpack[CollectrSetsStreamParams]) -> BinaryIO: ...
    @overload
    async def sets(self, **params: Unpack[CollectrSetsTextResponseParams]) -> str: ...
    @overload
    async def sets(self, **params: Unpack[CollectrSetsDefaultParams]) -> CollectrSetsResponse: ...
    @overload
    async def showcase(self, **params: Unpack[CollectrShowcaseStreamParams]) -> BinaryIO: ...
    @overload
    async def showcase(self, **params: Unpack[CollectrShowcaseTextResponseParams]) -> str: ...
    @overload
    async def showcase(self, **params: Unpack[CollectrShowcaseDefaultParams]) -> CollectrShowcaseResponse: ...
    @overload
    async def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersStreamParams]) -> BinaryIO: ...
    @overload
    async def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersTextResponseParams]) -> str: ...
    @overload
    async def showcase_banners(self, **params: Unpack[CollectrShowcaseBannersDefaultParams]) -> CollectrShowcaseBannersResponse: ...
    @overload
    async def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesTextResponseParams]) -> str: ...
    @overload
    async def showcase_categories(self, **params: Unpack[CollectrShowcaseCategoriesDefaultParams]) -> CollectrShowcaseCategoriesResponse: ...
    @overload
    async def showcases(self, **params: Unpack[CollectrShowcasesStreamParams]) -> BinaryIO: ...
    @overload
    async def showcases(self, **params: Unpack[CollectrShowcasesTextResponseParams]) -> str: ...
    @overload
    async def showcases(self, **params: Unpack[CollectrShowcasesDefaultParams]) -> CollectrShowcasesResponse: ...
    @overload
    async def suggest(self, **params: Unpack[CollectrSuggestStreamParams]) -> BinaryIO: ...
    @overload
    async def suggest(self, **params: Unpack[CollectrSuggestTextResponseParams]) -> str: ...
    @overload
    async def suggest(self, **params: Unpack[CollectrSuggestDefaultParams]) -> CollectrSuggestResponse: ...
    @overload
    async def trending(self, **params: Unpack[CollectrTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def trending(self, **params: Unpack[CollectrTrendingTextResponseParams]) -> str: ...
    @overload
    async def trending(self, **params: Unpack[CollectrTrendingDefaultParams]) -> CollectrTrendingResponse: ...

CollectrFiltersDefaultParams = TypedDict('CollectrFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'kind': NotRequired[Literal['categories', 'filters', 'sorts', 'grades', 'currencies']],
}, total=False)

CollectrFiltersTextResponseParams = TypedDict('CollectrFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'kind': NotRequired[Literal['categories', 'filters', 'sorts', 'grades', 'currencies']],
}, total=False)

CollectrFiltersStreamParams = TypedDict('CollectrFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'kind': NotRequired[Literal['categories', 'filters', 'sorts', 'grades', 'currencies']],
}, total=False)

CollectrProductDefaultParams = TypedDict('CollectrProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'id': Required[int],
}, total=False)

CollectrProductTextResponseParams = TypedDict('CollectrProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'id': Required[int],
}, total=False)

CollectrProductStreamParams = TypedDict('CollectrProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'id': Required[int],
}, total=False)

CollectrSearchDefaultParams = TypedDict('CollectrSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': NotRequired[str],
    'category': NotRequired[int],
    'type': NotRequired[Literal['cards', 'sealed']],
    'language': NotRequired[Literal['en', 'jp', 'cn']],
    'set_id': NotRequired[int],
    'min_value': NotRequired[float],
    'max_value': NotRequired[float],
    'sort': NotRequired[Literal['price', 'priceChange', 'cardNumber', 'productName', 'dateAdded', 'percentChange', 'trendingToday']],
    'order': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
    'stacked': NotRequired[bool],
}, total=False)

CollectrSearchTextResponseParams = TypedDict('CollectrSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': NotRequired[str],
    'category': NotRequired[int],
    'type': NotRequired[Literal['cards', 'sealed']],
    'language': NotRequired[Literal['en', 'jp', 'cn']],
    'set_id': NotRequired[int],
    'min_value': NotRequired[float],
    'max_value': NotRequired[float],
    'sort': NotRequired[Literal['price', 'priceChange', 'cardNumber', 'productName', 'dateAdded', 'percentChange', 'trendingToday']],
    'order': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
    'stacked': NotRequired[bool],
}, total=False)

CollectrSearchStreamParams = TypedDict('CollectrSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': NotRequired[str],
    'category': NotRequired[int],
    'type': NotRequired[Literal['cards', 'sealed']],
    'language': NotRequired[Literal['en', 'jp', 'cn']],
    'set_id': NotRequired[int],
    'min_value': NotRequired[float],
    'max_value': NotRequired[float],
    'sort': NotRequired[Literal['price', 'priceChange', 'cardNumber', 'productName', 'dateAdded', 'percentChange', 'trendingToday']],
    'order': NotRequired[Literal['asc', 'desc']],
    'offset': NotRequired[int],
    'stacked': NotRequired[bool],
}, total=False)

CollectrSetAnalyticsDefaultParams = TypedDict('CollectrSetAnalyticsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'set_id': Required[int],
}, total=False)

CollectrSetAnalyticsTextResponseParams = TypedDict('CollectrSetAnalyticsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'set_id': Required[int],
}, total=False)

CollectrSetAnalyticsStreamParams = TypedDict('CollectrSetAnalyticsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'set_id': Required[int],
}, total=False)

CollectrSetsDefaultParams = TypedDict('CollectrSetsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'category': Required[int],
    'language': NotRequired[Literal['en', 'jp', 'cn', 'dex']],
}, total=False)

CollectrSetsTextResponseParams = TypedDict('CollectrSetsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'category': Required[int],
    'language': NotRequired[Literal['en', 'jp', 'cn', 'dex']],
}, total=False)

CollectrSetsStreamParams = TypedDict('CollectrSetsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'category': Required[int],
    'language': NotRequired[Literal['en', 'jp', 'cn', 'dex']],
}, total=False)

CollectrShowcaseDefaultParams = TypedDict('CollectrShowcaseDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'profile': Required[str],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'type': NotRequired[Literal['cards', 'sealed']],
    'language': NotRequired[Literal['en', 'jp', 'cn']],
    'grading': NotRequired[Literal['graded', 'ungraded']],
    'watchlist': NotRequired[bool],
    'min_value': NotRequired[float],
    'max_value': NotRequired[float],
    'collection': NotRequired[str],
    'offset': NotRequired[int],
    'stacked': NotRequired[bool],
}, total=False)

CollectrShowcaseTextResponseParams = TypedDict('CollectrShowcaseTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'profile': Required[str],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'type': NotRequired[Literal['cards', 'sealed']],
    'language': NotRequired[Literal['en', 'jp', 'cn']],
    'grading': NotRequired[Literal['graded', 'ungraded']],
    'watchlist': NotRequired[bool],
    'min_value': NotRequired[float],
    'max_value': NotRequired[float],
    'collection': NotRequired[str],
    'offset': NotRequired[int],
    'stacked': NotRequired[bool],
}, total=False)

CollectrShowcaseStreamParams = TypedDict('CollectrShowcaseStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'profile': Required[str],
    'q': NotRequired[str],
    'category': NotRequired[str],
    'type': NotRequired[Literal['cards', 'sealed']],
    'language': NotRequired[Literal['en', 'jp', 'cn']],
    'grading': NotRequired[Literal['graded', 'ungraded']],
    'watchlist': NotRequired[bool],
    'min_value': NotRequired[float],
    'max_value': NotRequired[float],
    'collection': NotRequired[str],
    'offset': NotRequired[int],
    'stacked': NotRequired[bool],
}, total=False)

CollectrShowcaseBannersDefaultParams = TypedDict('CollectrShowcaseBannersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CollectrShowcaseBannersTextResponseParams = TypedDict('CollectrShowcaseBannersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CollectrShowcaseBannersStreamParams = TypedDict('CollectrShowcaseBannersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CollectrShowcaseCategoriesDefaultParams = TypedDict('CollectrShowcaseCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CollectrShowcaseCategoriesTextResponseParams = TypedDict('CollectrShowcaseCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CollectrShowcaseCategoriesStreamParams = TypedDict('CollectrShowcaseCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

CollectrShowcasesDefaultParams = TypedDict('CollectrShowcasesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

CollectrShowcasesTextResponseParams = TypedDict('CollectrShowcasesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

CollectrShowcasesStreamParams = TypedDict('CollectrShowcasesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'offset': NotRequired[int],
}, total=False)

CollectrSuggestDefaultParams = TypedDict('CollectrSuggestDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
    'set_id': NotRequired[int],
}, total=False)

CollectrSuggestTextResponseParams = TypedDict('CollectrSuggestTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
    'set_id': NotRequired[int],
}, total=False)

CollectrSuggestStreamParams = TypedDict('CollectrSuggestStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
    'set_id': NotRequired[int],
}, total=False)

CollectrTrendingDefaultParams = TypedDict('CollectrTrendingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

CollectrTrendingTextResponseParams = TypedDict('CollectrTrendingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

CollectrTrendingStreamParams = TypedDict('CollectrTrendingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
