"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class SheinClient(CrawloraClient):
    """Synchronous SHEIN API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-shein-python/0.1.0')
        super().__init__(*args, **kwargs)

    def brands(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-brands', params, response_type=response_type, timeout=timeout, headers=headers)

    def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def category_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-category-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def category_goods(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-category-goods', params, response_type=response_type, timeout=timeout, headers=headers)

    def category_nav(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-category-nav', params, response_type=response_type, timeout=timeout, headers=headers)

    def countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    def deals_products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-deals-products', params, response_type=response_type, timeout=timeout, headers=headers)

    def deals_tabs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-deals-tabs', params, response_type=response_type, timeout=timeout, headers=headers)

    def products_aggregation_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-products-aggregation-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    def products_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-products-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    def products_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-products-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def search_autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-search-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    def search_keywords(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-search-keywords', params, response_type=response_type, timeout=timeout, headers=headers)

    def store(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-store', params, response_type=response_type, timeout=timeout, headers=headers)

    def store_products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-store-products', params, response_type=response_type, timeout=timeout, headers=headers)

    def trending_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-trending-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    def trending_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('shein-trending-filters', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncSheinClient(AsyncCrawloraClient):
    """Asynchronous SHEIN API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-shein-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def brands(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-brands', params, response_type=response_type, timeout=timeout, headers=headers)

    async def categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def category_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-category-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def category_goods(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-category-goods', params, response_type=response_type, timeout=timeout, headers=headers)

    async def category_nav(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-category-nav', params, response_type=response_type, timeout=timeout, headers=headers)

    async def countries(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-countries', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deals_products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-deals-products', params, response_type=response_type, timeout=timeout, headers=headers)

    async def deals_tabs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-deals-tabs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def products_aggregation_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-products-aggregation-filters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def products_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-products-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    async def products_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-products-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search_autocomplete(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-search-autocomplete', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search_keywords(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-search-keywords', params, response_type=response_type, timeout=timeout, headers=headers)

    async def store(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-store', params, response_type=response_type, timeout=timeout, headers=headers)

    async def store_products(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-store-products', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trending_categories(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-trending-categories', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trending_filters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('shein-trending-filters', params, response_type=response_type, timeout=timeout, headers=headers)
