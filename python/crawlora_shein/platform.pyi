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
    'msg': NotRequired[Any],
}, total=False)

ModelSheinTrendingFiltersResponseDoc = TypedDict('ModelSheinTrendingFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinTrendingFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinTrendingFiltersResponse = TypedDict('ModelSheinTrendingFiltersResponse', {
    'categories': NotRequired[list[ModelSheinTrendFilterCategory]],
    'collections': NotRequired[list[ModelSheinTrendCollection]],
}, total=False)

ModelSheinTrendCollection = TypedDict('ModelSheinTrendCollection', {
    'tab_id': NotRequired[str],
    'tab_name': NotRequired[str],
    'tab_name_en': NotRequired[str],
    'tab_type': NotRequired[str],
}, total=False)

ModelSheinTrendFilterCategory = TypedDict('ModelSheinTrendFilterCategory', {
    'cat_id': NotRequired[str],
    'category_name': NotRequired[str],
}, total=False)

ModelSheinTrendingCategoriesResponseDoc = TypedDict('ModelSheinTrendingCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinTrendingCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinTrendingCategoriesResponse = TypedDict('ModelSheinTrendingCategoriesResponse', {
    'categories': NotRequired[list[ModelSheinTrendingCategory]],
}, total=False)

ModelSheinTrendingCategory = TypedDict('ModelSheinTrendingCategory', {
    'cat_id': NotRequired[str],
    'category_name': NotRequired[str],
    'goods_id': NotRequired[str],
    'image': NotRequired[str],
    'store_code': NotRequired[str],
}, total=False)

ModelSheinStoreProductsResponseDoc = TypedDict('ModelSheinStoreProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinStoreProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinStoreProductsResponse = TypedDict('ModelSheinStoreProductsResponse', {
    'category_id': NotRequired[str],
    'page': NotRequired[int],
    'products': NotRequired[list[ModelSheinProduct]],
    'store_code': NotRequired[str],
    'total': NotRequired[int],
}, total=False)

ModelSheinProduct = TypedDict('ModelSheinProduct', {
    'brand_code': NotRequired[str],
    'category_id': NotRequired[str],
    'category_name': NotRequired[str],
    'color_img': NotRequired[str],
    'comment_avg': NotRequired[str],
    'comment_count': NotRequired[int],
    'detail_images': NotRequired[list[str]],
    'goods_id': NotRequired[str],
    'goods_img': NotRequired[str],
    'goods_name': NotRequired[str],
    'goods_sn': NotRequired[str],
    'goods_url_name': NotRequired[str],
    'mall_code': NotRequired[str],
    'on_sale': NotRequired[bool],
    'retail_price': NotRequired[str],
    'sale_price': NotRequired[str],
    'sold_out': NotRequired[bool],
    'spu': NotRequired[str],
    'store_code': NotRequired[str],
    'usd_price': NotRequired[str],
}, total=False)

ModelSheinStoreResponseDoc = TypedDict('ModelSheinStoreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinStoreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinStoreResponse = TypedDict('ModelSheinStoreResponse', {
    'categories': NotRequired[list[ModelSheinStoreCategory]],
    'followers': NotRequired[str],
    'is_brand_store': NotRequired[bool],
    'is_choices_store': NotRequired[bool],
    'is_lifestyle_store': NotRequired[bool],
    'is_trends_store': NotRequired[bool],
    'seller_label': NotRequired[str],
    'store_code': NotRequired[str],
    'store_logo': NotRequired[str],
    'store_name': NotRequired[str],
}, total=False)

ModelSheinStoreCategory = TypedDict('ModelSheinStoreCategory', {
    'category_id': NotRequired[str],
    'category_name': NotRequired[str],
    'level': NotRequired[int],
    'product_count': NotRequired[int],
}, total=False)

ModelSheinSearchKeywordsResponseDoc = TypedDict('ModelSheinSearchKeywordsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinSearchKeywordsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinSearchKeywordsResponse = TypedDict('ModelSheinSearchKeywordsResponse', {
    'keywords': NotRequired[list[ModelSheinKeyword]],
}, total=False)

ModelSheinKeyword = TypedDict('ModelSheinKeyword', {
    'from': NotRequired[str],
    'type': NotRequired[str],
    'word': NotRequired[str],
    'word_id': NotRequired[str],
}, total=False)

ModelSheinAutocompleteResponseDoc = TypedDict('ModelSheinAutocompleteResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinAutocompleteResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinAutocompleteResponse = TypedDict('ModelSheinAutocompleteResponse', {
    'suggestions': NotRequired[list[ModelSheinAutocompleteSuggestion]],
    'word': NotRequired[str],
}, total=False)

ModelSheinAutocompleteSuggestion = TypedDict('ModelSheinAutocompleteSuggestion', {
    'type': NotRequired[str],
    'word': NotRequired[str],
    'word_id': NotRequired[str],
}, total=False)

ModelSheinProductsSearchResponseDoc = TypedDict('ModelSheinProductsSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinSearchProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinSearchProductsResponse = TypedDict('ModelSheinSearchProductsResponse', {
    'keyword': NotRequired[str],
    'origin_word': NotRequired[str],
    'page': NotRequired[int],
    'products': NotRequired[list[ModelSheinProduct]],
    'suggest_words': NotRequired[list[str]],
    'total': NotRequired[int],
}, total=False)

ModelSheinProductDetailResponseDoc = TypedDict('ModelSheinProductDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinProductDetail],
    'msg': NotRequired[str],
}, total=False)

ModelSheinProductDetail = TypedDict('ModelSheinProductDetail', {
    'brand_code': NotRequired[str],
    'category_id': NotRequired[str],
    'category_name': NotRequired[str],
    'color_variants': NotRequired[list[ModelSheinColorVariant]],
    'description': NotRequired[str],
    'goods_id': NotRequired[str],
    'goods_name': NotRequired[str],
    'goods_sn': NotRequired[str],
    'images': NotRequired[list[str]],
    'on_sale': NotRequired[bool],
    'retail_price': NotRequired[str],
    'sale_price': NotRequired[str],
    'size_guide_url': NotRequired[str],
    'sizes': NotRequired[list[ModelSheinSizeOption]],
    'skus': NotRequired[list[ModelSheinSkuVariant]],
    'store_code': NotRequired[str],
    'usd_price': NotRequired[str],
    'video_url': NotRequired[str],
}, total=False)

ModelSheinSkuVariant = TypedDict('ModelSheinSkuVariant', {
    'retail_price': NotRequired[str],
    'sale_price': NotRequired[str],
    'sku_code': NotRequired[str],
    'sku_sale_attr': NotRequired[str],
    'stock': NotRequired[str],
    'usd_price': NotRequired[str],
}, total=False)

ModelSheinSizeOption = TypedDict('ModelSheinSizeOption', {
    'attr_id': NotRequired[str],
    'attr_name': NotRequired[str],
    'attr_value_id': NotRequired[str],
    'attr_value_name': NotRequired[str],
}, total=False)

ModelSheinColorVariant = TypedDict('ModelSheinColorVariant', {
    'color_image': NotRequired[str],
    'color_name': NotRequired[str],
    'goods_id': NotRequired[str],
    'goods_sn': NotRequired[str],
    'goods_url_name': NotRequired[str],
    'image': NotRequired[str],
}, total=False)

ModelSheinAggregationFiltersResponseDoc = TypedDict('ModelSheinAggregationFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinAggregationFilters],
    'msg': NotRequired[str],
}, total=False)

ModelSheinAggregationFilters = TypedDict('ModelSheinAggregationFilters', {
    'category': NotRequired[ModelSheinFacetCategory],
    'filters': NotRequired[list[ModelSheinFacetGroup]],
    'keyword': NotRequired[str],
    'max_price': NotRequired[str],
    'min_price': NotRequired[str],
}, total=False)

ModelSheinFacetGroup = TypedDict('ModelSheinFacetGroup', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelSheinFacetOption]],
}, total=False)

ModelSheinFacetOption = TypedDict('ModelSheinFacetOption', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSheinFacetCategory = TypedDict('ModelSheinFacetCategory', {
    'children': NotRequired[list[ModelSheinFacetCategory]],
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSheinDealTabsResponseDoc = TypedDict('ModelSheinDealTabsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinDealTabsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinDealTabsResponse = TypedDict('ModelSheinDealTabsResponse', {
    'categories': NotRequired[list[ModelSheinDealCategory]],
    'for_you_tab': NotRequired[str],
}, total=False)

ModelSheinDealCategory = TypedDict('ModelSheinDealCategory', {
    'cat_id': NotRequired[str],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelSheinDealsProductsResponseDoc = TypedDict('ModelSheinDealsProductsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinDealsProductsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinDealsProductsResponse = TypedDict('ModelSheinDealsProductsResponse', {
    'page': NotRequired[int],
    'products': NotRequired[list[ModelSheinDealProduct]],
    'total': NotRequired[int],
}, total=False)

ModelSheinDealProduct = TypedDict('ModelSheinDealProduct', {
    'brand_code': NotRequired[str],
    'category_id': NotRequired[str],
    'category_name': NotRequired[str],
    'color_img': NotRequired[str],
    'comment_avg': NotRequired[str],
    'comment_count': NotRequired[int],
    'detail_images': NotRequired[list[str]],
    'goods_id': NotRequired[str],
    'goods_img': NotRequired[str],
    'goods_name': NotRequired[str],
    'goods_sn': NotRequired[str],
    'goods_url_name': NotRequired[str],
    'is_new_coupon': NotRequired[bool],
    'mall_code': NotRequired[str],
    'on_sale': NotRequired[bool],
    'retail_price': NotRequired[str],
    'sale_price': NotRequired[str],
    'sold_out': NotRequired[bool],
    'spu': NotRequired[str],
    'store_code': NotRequired[str],
    'usd_price': NotRequired[str],
}, total=False)

ModelSheinCountriesResponseDoc = TypedDict('ModelSheinCountriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinCountriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinCountriesResponse = TypedDict('ModelSheinCountriesResponse', {
    'countries': NotRequired[list[ModelSheinStorefront]],
    'default_country': NotRequired[str],
}, total=False)

ModelSheinStorefront = TypedDict('ModelSheinStorefront', {
    'country': NotRequired[str],
    'currency_symbol': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelSheinCategoryNavResponseDoc = TypedDict('ModelSheinCategoryNavResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinCategoryNavResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinCategoryNavResponse = TypedDict('ModelSheinCategoryNavResponse', {
    'cat_id': NotRequired[str],
    'navs': NotRequired[list[ModelSheinNavTab]],
    'tabs': NotRequired[list[ModelSheinNavTabGroup]],
}, total=False)

ModelSheinNavTabGroup = TypedDict('ModelSheinNavTabGroup', {
    'navs': NotRequired[list[ModelSheinNavTab]],
    'tab_id': NotRequired[str],
    'tab_name': NotRequired[str],
}, total=False)

ModelSheinNavTab = TypedDict('ModelSheinNavTab', {
    'goods_id': NotRequired[str],
    'nav_id': NotRequired[str],
    'nav_img': NotRequired[str],
    'nav_name': NotRequired[str],
    'nav_type': NotRequired[str],
}, total=False)

ModelSheinCategoryGoodsResponseDoc = TypedDict('ModelSheinCategoryGoodsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinCategoryGoodsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinCategoryGoodsResponse = TypedDict('ModelSheinCategoryGoodsResponse', {
    'cat_id': NotRequired[str],
    'category_name': NotRequired[str],
    'page': NotRequired[int],
    'products': NotRequired[list[ModelSheinProduct]],
    'total': NotRequired[int],
}, total=False)

ModelSheinCategoryFiltersResponseDoc = TypedDict('ModelSheinCategoryFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinCategoryFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinCategoryFiltersResponse = TypedDict('ModelSheinCategoryFiltersResponse', {
    'cat_id': NotRequired[str],
    'currency': NotRequired[str],
    'filters': NotRequired[list[ModelSheinFilter]],
    'max_price': NotRequired[float],
    'min_price': NotRequired[float],
}, total=False)

ModelSheinFilter = TypedDict('ModelSheinFilter', {
    'node_id': NotRequired[str],
    'node_name': NotRequired[str],
    'options': NotRequired[list[ModelSheinFilterOption]],
}, total=False)

ModelSheinFilterOption = TypedDict('ModelSheinFilterOption', {
    'node_id': NotRequired[str],
    'node_name': NotRequired[str],
}, total=False)

ModelSheinCategoriesResponseDoc = TypedDict('ModelSheinCategoriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinCategoriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinCategoriesResponse = TypedDict('ModelSheinCategoriesResponse', {
    'categories': NotRequired[list[ModelSheinCategoryNode]],
    'filters': NotRequired[list[ModelSheinFilter]],
}, total=False)

ModelSheinCategoryNode = TypedDict('ModelSheinCategoryNode', {
    'cat_id': NotRequired[str],
    'category_name': NotRequired[str],
    'children': NotRequired[list[ModelSheinCategoryNode]],
}, total=False)

ModelSheinBrandsResponseDoc = TypedDict('ModelSheinBrandsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelSheinBrandsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelSheinBrandsResponse = TypedDict('ModelSheinBrandsResponse', {
    'categories': NotRequired[list[ModelSheinBrandCategory]],
}, total=False)

ModelSheinBrandCategory = TypedDict('ModelSheinBrandCategory', {
    'cat_id': NotRequired[str],
    'category_name': NotRequired[str],
}, total=False)

SheinBrandsResponse = ModelSheinBrandsResponseDoc
SheinBrandsParams = TypedDict('SheinBrandsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SheinCategoriesResponse = ModelSheinCategoriesResponseDoc
SheinCategoriesParams = TypedDict('SheinCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SheinCategoryFiltersResponse = ModelSheinCategoryFiltersResponseDoc
SheinCategoryFiltersParams = TypedDict('SheinCategoryFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cat_id': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryGoodsResponse = ModelSheinCategoryGoodsResponseDoc
SheinCategoryGoodsParams = TypedDict('SheinCategoryGoodsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cat_id': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryNavResponse = ModelSheinCategoryNavResponseDoc
SheinCategoryNavParams = TypedDict('SheinCategoryNavParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'cat_id': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCountriesResponse = ModelSheinCountriesResponseDoc
SheinCountriesParams = TypedDict('SheinCountriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SheinDealsProductsResponse = ModelSheinDealsProductsResponseDoc
SheinDealsProductsParams = TypedDict('SheinDealsProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinDealsTabsResponse = ModelSheinDealTabsResponseDoc
SheinDealsTabsParams = TypedDict('SheinDealsTabsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SheinProductsAggregationFiltersResponse = ModelSheinAggregationFiltersResponseDoc
SheinProductsAggregationFiltersParams = TypedDict('SheinProductsAggregationFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': Required[str],
    'cat_id': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsDetailResponse = ModelSheinProductDetailResponseDoc
SheinProductsDetailParams = TypedDict('SheinProductsDetailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'goods_id': Required[str],
    'goods_sn': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsSearchResponse = ModelSheinProductsSearchResponseDoc
SheinProductsSearchParams = TypedDict('SheinProductsSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'keyword': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinSearchAutocompleteResponse = ModelSheinAutocompleteResponseDoc
SheinSearchAutocompleteParams = TypedDict('SheinSearchAutocompleteParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'word': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinSearchKeywordsResponse = ModelSheinSearchKeywordsResponseDoc
SheinSearchKeywordsParams = TypedDict('SheinSearchKeywordsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'scene': NotRequired[str],
    'word_type': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinStoreResponse = ModelSheinStoreResponseDoc
SheinStoreParams = TypedDict('SheinStoreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_code': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinStoreProductsResponse = ModelSheinStoreProductsResponseDoc
SheinStoreProductsParams = TypedDict('SheinStoreProductsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_code': Required[str],
    'category_id': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinTrendingCategoriesResponse = ModelSheinTrendingCategoriesResponseDoc
SheinTrendingCategoriesParams = TypedDict('SheinTrendingCategoriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

SheinTrendingFiltersResponse = ModelSheinTrendingFiltersResponseDoc
SheinTrendingFiltersParams = TypedDict('SheinTrendingFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class SheinGroup:
    @overload
    def brands(self, **params: Unpack[SheinBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[SheinBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[SheinBrandsDefaultParams]) -> SheinBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[SheinCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SheinCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SheinCategoriesDefaultParams]) -> SheinCategoriesResponse: ...
    @overload
    def category_filters(self, **params: Unpack[SheinCategoryFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def category_filters(self, **params: Unpack[SheinCategoryFiltersTextResponseParams]) -> str: ...
    @overload
    def category_filters(self, **params: Unpack[SheinCategoryFiltersDefaultParams]) -> SheinCategoryFiltersResponse: ...
    @overload
    def category_goods(self, **params: Unpack[SheinCategoryGoodsStreamParams]) -> BinaryIO: ...
    @overload
    def category_goods(self, **params: Unpack[SheinCategoryGoodsTextResponseParams]) -> str: ...
    @overload
    def category_goods(self, **params: Unpack[SheinCategoryGoodsDefaultParams]) -> SheinCategoryGoodsResponse: ...
    @overload
    def category_nav(self, **params: Unpack[SheinCategoryNavStreamParams]) -> BinaryIO: ...
    @overload
    def category_nav(self, **params: Unpack[SheinCategoryNavTextResponseParams]) -> str: ...
    @overload
    def category_nav(self, **params: Unpack[SheinCategoryNavDefaultParams]) -> SheinCategoryNavResponse: ...
    @overload
    def countries(self, **params: Unpack[SheinCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def countries(self, **params: Unpack[SheinCountriesTextResponseParams]) -> str: ...
    @overload
    def countries(self, **params: Unpack[SheinCountriesDefaultParams]) -> SheinCountriesResponse: ...
    @overload
    def deals_products(self, **params: Unpack[SheinDealsProductsStreamParams]) -> BinaryIO: ...
    @overload
    def deals_products(self, **params: Unpack[SheinDealsProductsTextResponseParams]) -> str: ...
    @overload
    def deals_products(self, **params: Unpack[SheinDealsProductsDefaultParams]) -> SheinDealsProductsResponse: ...
    @overload
    def deals_tabs(self, **params: Unpack[SheinDealsTabsStreamParams]) -> BinaryIO: ...
    @overload
    def deals_tabs(self, **params: Unpack[SheinDealsTabsTextResponseParams]) -> str: ...
    @overload
    def deals_tabs(self, **params: Unpack[SheinDealsTabsDefaultParams]) -> SheinDealsTabsResponse: ...
    @overload
    def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersTextResponseParams]) -> str: ...
    @overload
    def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersDefaultParams]) -> SheinProductsAggregationFiltersResponse: ...
    @overload
    def products_detail(self, **params: Unpack[SheinProductsDetailStreamParams]) -> BinaryIO: ...
    @overload
    def products_detail(self, **params: Unpack[SheinProductsDetailTextResponseParams]) -> str: ...
    @overload
    def products_detail(self, **params: Unpack[SheinProductsDetailDefaultParams]) -> SheinProductsDetailResponse: ...
    @overload
    def products_search(self, **params: Unpack[SheinProductsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def products_search(self, **params: Unpack[SheinProductsSearchTextResponseParams]) -> str: ...
    @overload
    def products_search(self, **params: Unpack[SheinProductsSearchDefaultParams]) -> SheinProductsSearchResponse: ...
    @overload
    def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteTextResponseParams]) -> str: ...
    @overload
    def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteDefaultParams]) -> SheinSearchAutocompleteResponse: ...
    @overload
    def search_keywords(self, **params: Unpack[SheinSearchKeywordsStreamParams]) -> BinaryIO: ...
    @overload
    def search_keywords(self, **params: Unpack[SheinSearchKeywordsTextResponseParams]) -> str: ...
    @overload
    def search_keywords(self, **params: Unpack[SheinSearchKeywordsDefaultParams]) -> SheinSearchKeywordsResponse: ...
    @overload
    def store(self, **params: Unpack[SheinStoreStreamParams]) -> BinaryIO: ...
    @overload
    def store(self, **params: Unpack[SheinStoreTextResponseParams]) -> str: ...
    @overload
    def store(self, **params: Unpack[SheinStoreDefaultParams]) -> SheinStoreResponse: ...
    @overload
    def store_products(self, **params: Unpack[SheinStoreProductsStreamParams]) -> BinaryIO: ...
    @overload
    def store_products(self, **params: Unpack[SheinStoreProductsTextResponseParams]) -> str: ...
    @overload
    def store_products(self, **params: Unpack[SheinStoreProductsDefaultParams]) -> SheinStoreProductsResponse: ...
    @overload
    def trending_categories(self, **params: Unpack[SheinTrendingCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def trending_categories(self, **params: Unpack[SheinTrendingCategoriesTextResponseParams]) -> str: ...
    @overload
    def trending_categories(self, **params: Unpack[SheinTrendingCategoriesDefaultParams]) -> SheinTrendingCategoriesResponse: ...
    @overload
    def trending_filters(self, **params: Unpack[SheinTrendingFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def trending_filters(self, **params: Unpack[SheinTrendingFiltersTextResponseParams]) -> str: ...
    @overload
    def trending_filters(self, **params: Unpack[SheinTrendingFiltersDefaultParams]) -> SheinTrendingFiltersResponse: ...

OperationId = Literal[
    'shein-brands',
    'shein-categories',
    'shein-category-filters',
    'shein-category-goods',
    'shein-category-nav',
    'shein-countries',
    'shein-deals-products',
    'shein-deals-tabs',
    'shein-products-aggregation-filters',
    'shein-products-detail',
    'shein-products-search',
    'shein-search-autocomplete',
    'shein-search-keywords',
    'shein-store',
    'shein-store-products',
    'shein-trending-categories',
    'shein-trending-filters',
]

class CrawloraClient:
    shein: SheinGroup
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
        operation_id: Literal['shein-brands'],
        params: SheinBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinBrandsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-categories'],
        params: SheinCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-category-filters'],
        params: SheinCategoryFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCategoryFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-category-goods'],
        params: SheinCategoryGoodsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCategoryGoodsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-category-nav'],
        params: SheinCategoryNavParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCategoryNavResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-countries'],
        params: SheinCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCountriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-deals-products'],
        params: SheinDealsProductsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinDealsProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-deals-tabs'],
        params: SheinDealsTabsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinDealsTabsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-products-aggregation-filters'],
        params: SheinProductsAggregationFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinProductsAggregationFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-products-detail'],
        params: SheinProductsDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinProductsDetailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-products-search'],
        params: SheinProductsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinProductsSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-search-autocomplete'],
        params: SheinSearchAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinSearchAutocompleteResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-search-keywords'],
        params: SheinSearchKeywordsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinSearchKeywordsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-store'],
        params: SheinStoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinStoreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-store-products'],
        params: SheinStoreProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinStoreProductsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-trending-categories'],
        params: SheinTrendingCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinTrendingCategoriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['shein-trending-filters'],
        params: SheinTrendingFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinTrendingFiltersResponse: ...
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
        operation_id: Literal['shein-brands'],
        params: SheinBrandsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinBrandsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-categories'],
        params: SheinCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-category-filters'],
        params: SheinCategoryFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCategoryFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-category-goods'],
        params: SheinCategoryGoodsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCategoryGoodsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-category-nav'],
        params: SheinCategoryNavParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCategoryNavResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-countries'],
        params: SheinCountriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinCountriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-deals-products'],
        params: SheinDealsProductsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinDealsProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-deals-tabs'],
        params: SheinDealsTabsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinDealsTabsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-products-aggregation-filters'],
        params: SheinProductsAggregationFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinProductsAggregationFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-products-detail'],
        params: SheinProductsDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinProductsDetailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-products-search'],
        params: SheinProductsSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinProductsSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-search-autocomplete'],
        params: SheinSearchAutocompleteParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinSearchAutocompleteResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-search-keywords'],
        params: SheinSearchKeywordsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinSearchKeywordsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-store'],
        params: SheinStoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinStoreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-store-products'],
        params: SheinStoreProductsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinStoreProductsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-trending-categories'],
        params: SheinTrendingCategoriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinTrendingCategoriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['shein-trending-filters'],
        params: SheinTrendingFiltersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> SheinTrendingFiltersResponse: ...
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

class SheinClient(CrawloraClient):
    def __enter__(self) -> SheinClient: ...
    @overload
    def brands(self, **params: Unpack[SheinBrandsStreamParams]) -> BinaryIO: ...
    @overload
    def brands(self, **params: Unpack[SheinBrandsTextResponseParams]) -> str: ...
    @overload
    def brands(self, **params: Unpack[SheinBrandsDefaultParams]) -> SheinBrandsResponse: ...
    @overload
    def categories(self, **params: Unpack[SheinCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def categories(self, **params: Unpack[SheinCategoriesTextResponseParams]) -> str: ...
    @overload
    def categories(self, **params: Unpack[SheinCategoriesDefaultParams]) -> SheinCategoriesResponse: ...
    @overload
    def category_filters(self, **params: Unpack[SheinCategoryFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def category_filters(self, **params: Unpack[SheinCategoryFiltersTextResponseParams]) -> str: ...
    @overload
    def category_filters(self, **params: Unpack[SheinCategoryFiltersDefaultParams]) -> SheinCategoryFiltersResponse: ...
    @overload
    def category_goods(self, **params: Unpack[SheinCategoryGoodsStreamParams]) -> BinaryIO: ...
    @overload
    def category_goods(self, **params: Unpack[SheinCategoryGoodsTextResponseParams]) -> str: ...
    @overload
    def category_goods(self, **params: Unpack[SheinCategoryGoodsDefaultParams]) -> SheinCategoryGoodsResponse: ...
    @overload
    def category_nav(self, **params: Unpack[SheinCategoryNavStreamParams]) -> BinaryIO: ...
    @overload
    def category_nav(self, **params: Unpack[SheinCategoryNavTextResponseParams]) -> str: ...
    @overload
    def category_nav(self, **params: Unpack[SheinCategoryNavDefaultParams]) -> SheinCategoryNavResponse: ...
    @overload
    def countries(self, **params: Unpack[SheinCountriesStreamParams]) -> BinaryIO: ...
    @overload
    def countries(self, **params: Unpack[SheinCountriesTextResponseParams]) -> str: ...
    @overload
    def countries(self, **params: Unpack[SheinCountriesDefaultParams]) -> SheinCountriesResponse: ...
    @overload
    def deals_products(self, **params: Unpack[SheinDealsProductsStreamParams]) -> BinaryIO: ...
    @overload
    def deals_products(self, **params: Unpack[SheinDealsProductsTextResponseParams]) -> str: ...
    @overload
    def deals_products(self, **params: Unpack[SheinDealsProductsDefaultParams]) -> SheinDealsProductsResponse: ...
    @overload
    def deals_tabs(self, **params: Unpack[SheinDealsTabsStreamParams]) -> BinaryIO: ...
    @overload
    def deals_tabs(self, **params: Unpack[SheinDealsTabsTextResponseParams]) -> str: ...
    @overload
    def deals_tabs(self, **params: Unpack[SheinDealsTabsDefaultParams]) -> SheinDealsTabsResponse: ...
    @overload
    def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersTextResponseParams]) -> str: ...
    @overload
    def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersDefaultParams]) -> SheinProductsAggregationFiltersResponse: ...
    @overload
    def products_detail(self, **params: Unpack[SheinProductsDetailStreamParams]) -> BinaryIO: ...
    @overload
    def products_detail(self, **params: Unpack[SheinProductsDetailTextResponseParams]) -> str: ...
    @overload
    def products_detail(self, **params: Unpack[SheinProductsDetailDefaultParams]) -> SheinProductsDetailResponse: ...
    @overload
    def products_search(self, **params: Unpack[SheinProductsSearchStreamParams]) -> BinaryIO: ...
    @overload
    def products_search(self, **params: Unpack[SheinProductsSearchTextResponseParams]) -> str: ...
    @overload
    def products_search(self, **params: Unpack[SheinProductsSearchDefaultParams]) -> SheinProductsSearchResponse: ...
    @overload
    def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteTextResponseParams]) -> str: ...
    @overload
    def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteDefaultParams]) -> SheinSearchAutocompleteResponse: ...
    @overload
    def search_keywords(self, **params: Unpack[SheinSearchKeywordsStreamParams]) -> BinaryIO: ...
    @overload
    def search_keywords(self, **params: Unpack[SheinSearchKeywordsTextResponseParams]) -> str: ...
    @overload
    def search_keywords(self, **params: Unpack[SheinSearchKeywordsDefaultParams]) -> SheinSearchKeywordsResponse: ...
    @overload
    def store(self, **params: Unpack[SheinStoreStreamParams]) -> BinaryIO: ...
    @overload
    def store(self, **params: Unpack[SheinStoreTextResponseParams]) -> str: ...
    @overload
    def store(self, **params: Unpack[SheinStoreDefaultParams]) -> SheinStoreResponse: ...
    @overload
    def store_products(self, **params: Unpack[SheinStoreProductsStreamParams]) -> BinaryIO: ...
    @overload
    def store_products(self, **params: Unpack[SheinStoreProductsTextResponseParams]) -> str: ...
    @overload
    def store_products(self, **params: Unpack[SheinStoreProductsDefaultParams]) -> SheinStoreProductsResponse: ...
    @overload
    def trending_categories(self, **params: Unpack[SheinTrendingCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    def trending_categories(self, **params: Unpack[SheinTrendingCategoriesTextResponseParams]) -> str: ...
    @overload
    def trending_categories(self, **params: Unpack[SheinTrendingCategoriesDefaultParams]) -> SheinTrendingCategoriesResponse: ...
    @overload
    def trending_filters(self, **params: Unpack[SheinTrendingFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def trending_filters(self, **params: Unpack[SheinTrendingFiltersTextResponseParams]) -> str: ...
    @overload
    def trending_filters(self, **params: Unpack[SheinTrendingFiltersDefaultParams]) -> SheinTrendingFiltersResponse: ...

class AsyncSheinClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncSheinClient: ...
    shein: _AsyncSheinGroup
    @overload
    async def brands(self, **params: Unpack[SheinBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[SheinBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[SheinBrandsDefaultParams]) -> SheinBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[SheinCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SheinCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SheinCategoriesDefaultParams]) -> SheinCategoriesResponse: ...
    @overload
    async def category_filters(self, **params: Unpack[SheinCategoryFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def category_filters(self, **params: Unpack[SheinCategoryFiltersTextResponseParams]) -> str: ...
    @overload
    async def category_filters(self, **params: Unpack[SheinCategoryFiltersDefaultParams]) -> SheinCategoryFiltersResponse: ...
    @overload
    async def category_goods(self, **params: Unpack[SheinCategoryGoodsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_goods(self, **params: Unpack[SheinCategoryGoodsTextResponseParams]) -> str: ...
    @overload
    async def category_goods(self, **params: Unpack[SheinCategoryGoodsDefaultParams]) -> SheinCategoryGoodsResponse: ...
    @overload
    async def category_nav(self, **params: Unpack[SheinCategoryNavStreamParams]) -> BinaryIO: ...
    @overload
    async def category_nav(self, **params: Unpack[SheinCategoryNavTextResponseParams]) -> str: ...
    @overload
    async def category_nav(self, **params: Unpack[SheinCategoryNavDefaultParams]) -> SheinCategoryNavResponse: ...
    @overload
    async def countries(self, **params: Unpack[SheinCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def countries(self, **params: Unpack[SheinCountriesTextResponseParams]) -> str: ...
    @overload
    async def countries(self, **params: Unpack[SheinCountriesDefaultParams]) -> SheinCountriesResponse: ...
    @overload
    async def deals_products(self, **params: Unpack[SheinDealsProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals_products(self, **params: Unpack[SheinDealsProductsTextResponseParams]) -> str: ...
    @overload
    async def deals_products(self, **params: Unpack[SheinDealsProductsDefaultParams]) -> SheinDealsProductsResponse: ...
    @overload
    async def deals_tabs(self, **params: Unpack[SheinDealsTabsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals_tabs(self, **params: Unpack[SheinDealsTabsTextResponseParams]) -> str: ...
    @overload
    async def deals_tabs(self, **params: Unpack[SheinDealsTabsDefaultParams]) -> SheinDealsTabsResponse: ...
    @overload
    async def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersTextResponseParams]) -> str: ...
    @overload
    async def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersDefaultParams]) -> SheinProductsAggregationFiltersResponse: ...
    @overload
    async def products_detail(self, **params: Unpack[SheinProductsDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def products_detail(self, **params: Unpack[SheinProductsDetailTextResponseParams]) -> str: ...
    @overload
    async def products_detail(self, **params: Unpack[SheinProductsDetailDefaultParams]) -> SheinProductsDetailResponse: ...
    @overload
    async def products_search(self, **params: Unpack[SheinProductsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def products_search(self, **params: Unpack[SheinProductsSearchTextResponseParams]) -> str: ...
    @overload
    async def products_search(self, **params: Unpack[SheinProductsSearchDefaultParams]) -> SheinProductsSearchResponse: ...
    @overload
    async def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteDefaultParams]) -> SheinSearchAutocompleteResponse: ...
    @overload
    async def search_keywords(self, **params: Unpack[SheinSearchKeywordsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_keywords(self, **params: Unpack[SheinSearchKeywordsTextResponseParams]) -> str: ...
    @overload
    async def search_keywords(self, **params: Unpack[SheinSearchKeywordsDefaultParams]) -> SheinSearchKeywordsResponse: ...
    @overload
    async def store(self, **params: Unpack[SheinStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def store(self, **params: Unpack[SheinStoreTextResponseParams]) -> str: ...
    @overload
    async def store(self, **params: Unpack[SheinStoreDefaultParams]) -> SheinStoreResponse: ...
    @overload
    async def store_products(self, **params: Unpack[SheinStoreProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def store_products(self, **params: Unpack[SheinStoreProductsTextResponseParams]) -> str: ...
    @overload
    async def store_products(self, **params: Unpack[SheinStoreProductsDefaultParams]) -> SheinStoreProductsResponse: ...
    @overload
    async def trending_categories(self, **params: Unpack[SheinTrendingCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_categories(self, **params: Unpack[SheinTrendingCategoriesTextResponseParams]) -> str: ...
    @overload
    async def trending_categories(self, **params: Unpack[SheinTrendingCategoriesDefaultParams]) -> SheinTrendingCategoriesResponse: ...
    @overload
    async def trending_filters(self, **params: Unpack[SheinTrendingFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_filters(self, **params: Unpack[SheinTrendingFiltersTextResponseParams]) -> str: ...
    @overload
    async def trending_filters(self, **params: Unpack[SheinTrendingFiltersDefaultParams]) -> SheinTrendingFiltersResponse: ...

class _AsyncSheinGroup:
    @overload
    async def brands(self, **params: Unpack[SheinBrandsStreamParams]) -> BinaryIO: ...
    @overload
    async def brands(self, **params: Unpack[SheinBrandsTextResponseParams]) -> str: ...
    @overload
    async def brands(self, **params: Unpack[SheinBrandsDefaultParams]) -> SheinBrandsResponse: ...
    @overload
    async def categories(self, **params: Unpack[SheinCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def categories(self, **params: Unpack[SheinCategoriesTextResponseParams]) -> str: ...
    @overload
    async def categories(self, **params: Unpack[SheinCategoriesDefaultParams]) -> SheinCategoriesResponse: ...
    @overload
    async def category_filters(self, **params: Unpack[SheinCategoryFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def category_filters(self, **params: Unpack[SheinCategoryFiltersTextResponseParams]) -> str: ...
    @overload
    async def category_filters(self, **params: Unpack[SheinCategoryFiltersDefaultParams]) -> SheinCategoryFiltersResponse: ...
    @overload
    async def category_goods(self, **params: Unpack[SheinCategoryGoodsStreamParams]) -> BinaryIO: ...
    @overload
    async def category_goods(self, **params: Unpack[SheinCategoryGoodsTextResponseParams]) -> str: ...
    @overload
    async def category_goods(self, **params: Unpack[SheinCategoryGoodsDefaultParams]) -> SheinCategoryGoodsResponse: ...
    @overload
    async def category_nav(self, **params: Unpack[SheinCategoryNavStreamParams]) -> BinaryIO: ...
    @overload
    async def category_nav(self, **params: Unpack[SheinCategoryNavTextResponseParams]) -> str: ...
    @overload
    async def category_nav(self, **params: Unpack[SheinCategoryNavDefaultParams]) -> SheinCategoryNavResponse: ...
    @overload
    async def countries(self, **params: Unpack[SheinCountriesStreamParams]) -> BinaryIO: ...
    @overload
    async def countries(self, **params: Unpack[SheinCountriesTextResponseParams]) -> str: ...
    @overload
    async def countries(self, **params: Unpack[SheinCountriesDefaultParams]) -> SheinCountriesResponse: ...
    @overload
    async def deals_products(self, **params: Unpack[SheinDealsProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals_products(self, **params: Unpack[SheinDealsProductsTextResponseParams]) -> str: ...
    @overload
    async def deals_products(self, **params: Unpack[SheinDealsProductsDefaultParams]) -> SheinDealsProductsResponse: ...
    @overload
    async def deals_tabs(self, **params: Unpack[SheinDealsTabsStreamParams]) -> BinaryIO: ...
    @overload
    async def deals_tabs(self, **params: Unpack[SheinDealsTabsTextResponseParams]) -> str: ...
    @overload
    async def deals_tabs(self, **params: Unpack[SheinDealsTabsDefaultParams]) -> SheinDealsTabsResponse: ...
    @overload
    async def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersTextResponseParams]) -> str: ...
    @overload
    async def products_aggregation_filters(self, **params: Unpack[SheinProductsAggregationFiltersDefaultParams]) -> SheinProductsAggregationFiltersResponse: ...
    @overload
    async def products_detail(self, **params: Unpack[SheinProductsDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def products_detail(self, **params: Unpack[SheinProductsDetailTextResponseParams]) -> str: ...
    @overload
    async def products_detail(self, **params: Unpack[SheinProductsDetailDefaultParams]) -> SheinProductsDetailResponse: ...
    @overload
    async def products_search(self, **params: Unpack[SheinProductsSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def products_search(self, **params: Unpack[SheinProductsSearchTextResponseParams]) -> str: ...
    @overload
    async def products_search(self, **params: Unpack[SheinProductsSearchDefaultParams]) -> SheinProductsSearchResponse: ...
    @overload
    async def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteStreamParams]) -> BinaryIO: ...
    @overload
    async def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteTextResponseParams]) -> str: ...
    @overload
    async def search_autocomplete(self, **params: Unpack[SheinSearchAutocompleteDefaultParams]) -> SheinSearchAutocompleteResponse: ...
    @overload
    async def search_keywords(self, **params: Unpack[SheinSearchKeywordsStreamParams]) -> BinaryIO: ...
    @overload
    async def search_keywords(self, **params: Unpack[SheinSearchKeywordsTextResponseParams]) -> str: ...
    @overload
    async def search_keywords(self, **params: Unpack[SheinSearchKeywordsDefaultParams]) -> SheinSearchKeywordsResponse: ...
    @overload
    async def store(self, **params: Unpack[SheinStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def store(self, **params: Unpack[SheinStoreTextResponseParams]) -> str: ...
    @overload
    async def store(self, **params: Unpack[SheinStoreDefaultParams]) -> SheinStoreResponse: ...
    @overload
    async def store_products(self, **params: Unpack[SheinStoreProductsStreamParams]) -> BinaryIO: ...
    @overload
    async def store_products(self, **params: Unpack[SheinStoreProductsTextResponseParams]) -> str: ...
    @overload
    async def store_products(self, **params: Unpack[SheinStoreProductsDefaultParams]) -> SheinStoreProductsResponse: ...
    @overload
    async def trending_categories(self, **params: Unpack[SheinTrendingCategoriesStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_categories(self, **params: Unpack[SheinTrendingCategoriesTextResponseParams]) -> str: ...
    @overload
    async def trending_categories(self, **params: Unpack[SheinTrendingCategoriesDefaultParams]) -> SheinTrendingCategoriesResponse: ...
    @overload
    async def trending_filters(self, **params: Unpack[SheinTrendingFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def trending_filters(self, **params: Unpack[SheinTrendingFiltersTextResponseParams]) -> str: ...
    @overload
    async def trending_filters(self, **params: Unpack[SheinTrendingFiltersDefaultParams]) -> SheinTrendingFiltersResponse: ...

SheinBrandsDefaultParams = TypedDict('SheinBrandsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SheinBrandsTextResponseParams = TypedDict('SheinBrandsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SheinBrandsStreamParams = TypedDict('SheinBrandsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SheinCategoriesDefaultParams = TypedDict('SheinCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SheinCategoriesTextResponseParams = TypedDict('SheinCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SheinCategoriesStreamParams = TypedDict('SheinCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SheinCategoryFiltersDefaultParams = TypedDict('SheinCategoryFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cat_id': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryFiltersTextResponseParams = TypedDict('SheinCategoryFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cat_id': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryFiltersStreamParams = TypedDict('SheinCategoryFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cat_id': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryGoodsDefaultParams = TypedDict('SheinCategoryGoodsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cat_id': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryGoodsTextResponseParams = TypedDict('SheinCategoryGoodsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cat_id': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryGoodsStreamParams = TypedDict('SheinCategoryGoodsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cat_id': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryNavDefaultParams = TypedDict('SheinCategoryNavDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'cat_id': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryNavTextResponseParams = TypedDict('SheinCategoryNavTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'cat_id': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCategoryNavStreamParams = TypedDict('SheinCategoryNavStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'cat_id': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinCountriesDefaultParams = TypedDict('SheinCountriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SheinCountriesTextResponseParams = TypedDict('SheinCountriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SheinCountriesStreamParams = TypedDict('SheinCountriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SheinDealsProductsDefaultParams = TypedDict('SheinDealsProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinDealsProductsTextResponseParams = TypedDict('SheinDealsProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinDealsProductsStreamParams = TypedDict('SheinDealsProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinDealsTabsDefaultParams = TypedDict('SheinDealsTabsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SheinDealsTabsTextResponseParams = TypedDict('SheinDealsTabsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SheinDealsTabsStreamParams = TypedDict('SheinDealsTabsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SheinProductsAggregationFiltersDefaultParams = TypedDict('SheinProductsAggregationFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': Required[str],
    'cat_id': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsAggregationFiltersTextResponseParams = TypedDict('SheinProductsAggregationFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': Required[str],
    'cat_id': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsAggregationFiltersStreamParams = TypedDict('SheinProductsAggregationFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': Required[str],
    'cat_id': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsDetailDefaultParams = TypedDict('SheinProductsDetailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'goods_id': Required[str],
    'goods_sn': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsDetailTextResponseParams = TypedDict('SheinProductsDetailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'goods_id': Required[str],
    'goods_sn': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsDetailStreamParams = TypedDict('SheinProductsDetailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'goods_id': Required[str],
    'goods_sn': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsSearchDefaultParams = TypedDict('SheinProductsSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'keyword': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsSearchTextResponseParams = TypedDict('SheinProductsSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'keyword': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinProductsSearchStreamParams = TypedDict('SheinProductsSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'keyword': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'sort': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinSearchAutocompleteDefaultParams = TypedDict('SheinSearchAutocompleteDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'word': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinSearchAutocompleteTextResponseParams = TypedDict('SheinSearchAutocompleteTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'word': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinSearchAutocompleteStreamParams = TypedDict('SheinSearchAutocompleteStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'word': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinSearchKeywordsDefaultParams = TypedDict('SheinSearchKeywordsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'scene': NotRequired[str],
    'word_type': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinSearchKeywordsTextResponseParams = TypedDict('SheinSearchKeywordsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'scene': NotRequired[str],
    'word_type': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinSearchKeywordsStreamParams = TypedDict('SheinSearchKeywordsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'scene': NotRequired[str],
    'word_type': NotRequired[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinStoreDefaultParams = TypedDict('SheinStoreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_code': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinStoreTextResponseParams = TypedDict('SheinStoreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_code': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinStoreStreamParams = TypedDict('SheinStoreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_code': Required[str],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinStoreProductsDefaultParams = TypedDict('SheinStoreProductsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_code': Required[str],
    'category_id': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinStoreProductsTextResponseParams = TypedDict('SheinStoreProductsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_code': Required[str],
    'category_id': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinStoreProductsStreamParams = TypedDict('SheinStoreProductsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_code': Required[str],
    'category_id': Required[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'country': NotRequired[Literal['AD', 'AE', 'AL', 'AM', 'AO', 'AR', 'AT', 'AU', 'BA', 'BE', 'BG', 'BH', 'BR', 'BY', 'CA', 'CH', 'CL', 'CO', 'CR', 'CY', 'CZ', 'DE', 'DK', 'DO', 'DZ', 'EC', 'EE', 'EG', 'ES', 'FI', 'FR', 'GB', 'GE', 'GH', 'GR', 'GT', 'GY', 'HK', 'HR', 'HU', 'ID', 'IE', 'IL', 'IS', 'IT', 'JO', 'JP', 'KR', 'KW', 'KZ', 'LB', 'LI', 'LT', 'LU', 'LV', 'MA', 'MC', 'MD', 'ME', 'MK', 'MN', 'MT', 'MX', 'MY', 'NG', 'NL', 'NO', 'NZ', 'OM', 'PE', 'PH', 'PK', 'PL', 'PR', 'PT', 'QA', 'RO', 'RS', 'RU', 'SA', 'SE', 'SG', 'SI', 'SK', 'SM', 'TH', 'TR', 'TT', 'TW', 'UA', 'US', 'UY', 'VA', 'VN', 'ZA', 'ZM']],
}, total=False)

SheinTrendingCategoriesDefaultParams = TypedDict('SheinTrendingCategoriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SheinTrendingCategoriesTextResponseParams = TypedDict('SheinTrendingCategoriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SheinTrendingCategoriesStreamParams = TypedDict('SheinTrendingCategoriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

SheinTrendingFiltersDefaultParams = TypedDict('SheinTrendingFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

SheinTrendingFiltersTextResponseParams = TypedDict('SheinTrendingFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

SheinTrendingFiltersStreamParams = TypedDict('SheinTrendingFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
