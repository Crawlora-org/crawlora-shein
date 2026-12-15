import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class SheinClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-shein-js/0.1.0" });
    this["brands"] = (...args) => this.request("shein-brands", ...args);
    this["categories"] = (...args) => this.request("shein-categories", ...args);
    this["categoryFilters"] = (...args) => this.request("shein-category-filters", ...args);
    this["categoryGoods"] = (...args) => this.request("shein-category-goods", ...args);
    this["categoryNav"] = (...args) => this.request("shein-category-nav", ...args);
    this["countries"] = (...args) => this.request("shein-countries", ...args);
    this["dealsProducts"] = (...args) => this.request("shein-deals-products", ...args);
    this["dealsTabs"] = (...args) => this.request("shein-deals-tabs", ...args);
    this["productsAggregationFilters"] = (...args) => this.request("shein-products-aggregation-filters", ...args);
    this["productsDetail"] = (...args) => this.request("shein-products-detail", ...args);
    this["productsSearch"] = (...args) => this.request("shein-products-search", ...args);
    this["searchAutocomplete"] = (...args) => this.request("shein-search-autocomplete", ...args);
    this["searchKeywords"] = (...args) => this.request("shein-search-keywords", ...args);
    this["store"] = (...args) => this.request("shein-store", ...args);
    this["storeProducts"] = (...args) => this.request("shein-store-products", ...args);
    this["trendingCategories"] = (...args) => this.request("shein-trending-categories", ...args);
    this["trendingFilters"] = (...args) => this.request("shein-trending-filters", ...args);
  }
}

export { SheinClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default SheinClient;
