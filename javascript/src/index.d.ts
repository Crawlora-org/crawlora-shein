import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class SheinClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  brands(params?: OperationParamsMap["shein-brands"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categories(params?: OperationParamsMap["shein-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryFilters(params: OperationParamsMap["shein-category-filters"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryGoods(params: OperationParamsMap["shein-category-goods"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  categoryNav(params: OperationParamsMap["shein-category-nav"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  countries(params?: OperationParamsMap["shein-countries"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dealsProducts(params?: OperationParamsMap["shein-deals-products"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dealsTabs(params?: OperationParamsMap["shein-deals-tabs"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productsAggregationFilters(params: OperationParamsMap["shein-products-aggregation-filters"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productsDetail(params: OperationParamsMap["shein-products-detail"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  productsSearch(params: OperationParamsMap["shein-products-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchAutocomplete(params: OperationParamsMap["shein-search-autocomplete"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  searchKeywords(params?: OperationParamsMap["shein-search-keywords"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  store(params: OperationParamsMap["shein-store"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  storeProducts(params: OperationParamsMap["shein-store-products"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trendingCategories(params?: OperationParamsMap["shein-trending-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trendingFilters(params?: OperationParamsMap["shein-trending-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  brands(params?: OperationParamsMap["shein-brands"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categories(params?: OperationParamsMap["shein-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryFilters(params: OperationParamsMap["shein-category-filters"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryGoods(params: OperationParamsMap["shein-category-goods"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  categoryNav(params: OperationParamsMap["shein-category-nav"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  countries(params?: OperationParamsMap["shein-countries"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dealsProducts(params?: OperationParamsMap["shein-deals-products"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dealsTabs(params?: OperationParamsMap["shein-deals-tabs"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productsAggregationFilters(params: OperationParamsMap["shein-products-aggregation-filters"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productsDetail(params: OperationParamsMap["shein-products-detail"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  productsSearch(params: OperationParamsMap["shein-products-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchAutocomplete(params: OperationParamsMap["shein-search-autocomplete"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  searchKeywords(params?: OperationParamsMap["shein-search-keywords"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  store(params: OperationParamsMap["shein-store"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  storeProducts(params: OperationParamsMap["shein-store-products"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trendingCategories(params?: OperationParamsMap["shein-trending-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trendingFilters(params?: OperationParamsMap["shein-trending-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  brands(...args: OperationRequestArgs<"shein-brands">): Promise<OperationResponseMap["shein-brands"]>;
  categories(...args: OperationRequestArgs<"shein-categories">): Promise<OperationResponseMap["shein-categories"]>;
  categoryFilters(...args: OperationRequestArgs<"shein-category-filters">): Promise<OperationResponseMap["shein-category-filters"]>;
  categoryGoods(...args: OperationRequestArgs<"shein-category-goods">): Promise<OperationResponseMap["shein-category-goods"]>;
  categoryNav(...args: OperationRequestArgs<"shein-category-nav">): Promise<OperationResponseMap["shein-category-nav"]>;
  countries(...args: OperationRequestArgs<"shein-countries">): Promise<OperationResponseMap["shein-countries"]>;
  dealsProducts(...args: OperationRequestArgs<"shein-deals-products">): Promise<OperationResponseMap["shein-deals-products"]>;
  dealsTabs(...args: OperationRequestArgs<"shein-deals-tabs">): Promise<OperationResponseMap["shein-deals-tabs"]>;
  productsAggregationFilters(...args: OperationRequestArgs<"shein-products-aggregation-filters">): Promise<OperationResponseMap["shein-products-aggregation-filters"]>;
  productsDetail(...args: OperationRequestArgs<"shein-products-detail">): Promise<OperationResponseMap["shein-products-detail"]>;
  productsSearch(...args: OperationRequestArgs<"shein-products-search">): Promise<OperationResponseMap["shein-products-search"]>;
  searchAutocomplete(...args: OperationRequestArgs<"shein-search-autocomplete">): Promise<OperationResponseMap["shein-search-autocomplete"]>;
  searchKeywords(...args: OperationRequestArgs<"shein-search-keywords">): Promise<OperationResponseMap["shein-search-keywords"]>;
  store(...args: OperationRequestArgs<"shein-store">): Promise<OperationResponseMap["shein-store"]>;
  storeProducts(...args: OperationRequestArgs<"shein-store-products">): Promise<OperationResponseMap["shein-store-products"]>;
  trendingCategories(...args: OperationRequestArgs<"shein-trending-categories">): Promise<OperationResponseMap["shein-trending-categories"]>;
  trendingFilters(...args: OperationRequestArgs<"shein-trending-filters">): Promise<OperationResponseMap["shein-trending-filters"]>;
}
export { SheinClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default SheinClient;
