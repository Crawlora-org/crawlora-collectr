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

export class CollectrClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  filters(params?: OperationParamsMap["collectr-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  product(params: OperationParamsMap["collectr-product"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params?: OperationParamsMap["collectr-search"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  setAnalytics(params: OperationParamsMap["collectr-set-analytics"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sets(params: OperationParamsMap["collectr-sets"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  showcase(params: OperationParamsMap["collectr-showcase"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  showcaseBanners(params?: OperationParamsMap["collectr-showcase-banners"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  showcaseCategories(params?: OperationParamsMap["collectr-showcase-categories"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  showcases(params?: OperationParamsMap["collectr-showcases"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  suggest(params: OperationParamsMap["collectr-suggest"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trending(params?: OperationParamsMap["collectr-trending"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  filters(params?: OperationParamsMap["collectr-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  product(params: OperationParamsMap["collectr-product"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params?: OperationParamsMap["collectr-search"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  setAnalytics(params: OperationParamsMap["collectr-set-analytics"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sets(params: OperationParamsMap["collectr-sets"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  showcase(params: OperationParamsMap["collectr-showcase"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  showcaseBanners(params?: OperationParamsMap["collectr-showcase-banners"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  showcaseCategories(params?: OperationParamsMap["collectr-showcase-categories"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  showcases(params?: OperationParamsMap["collectr-showcases"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  suggest(params: OperationParamsMap["collectr-suggest"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trending(params?: OperationParamsMap["collectr-trending"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  filters(...args: OperationRequestArgs<"collectr-filters">): Promise<OperationResponseMap["collectr-filters"]>;
  product(...args: OperationRequestArgs<"collectr-product">): Promise<OperationResponseMap["collectr-product"]>;
  search(...args: OperationRequestArgs<"collectr-search">): Promise<OperationResponseMap["collectr-search"]>;
  setAnalytics(...args: OperationRequestArgs<"collectr-set-analytics">): Promise<OperationResponseMap["collectr-set-analytics"]>;
  sets(...args: OperationRequestArgs<"collectr-sets">): Promise<OperationResponseMap["collectr-sets"]>;
  showcase(...args: OperationRequestArgs<"collectr-showcase">): Promise<OperationResponseMap["collectr-showcase"]>;
  showcaseBanners(...args: OperationRequestArgs<"collectr-showcase-banners">): Promise<OperationResponseMap["collectr-showcase-banners"]>;
  showcaseCategories(...args: OperationRequestArgs<"collectr-showcase-categories">): Promise<OperationResponseMap["collectr-showcase-categories"]>;
  showcases(...args: OperationRequestArgs<"collectr-showcases">): Promise<OperationResponseMap["collectr-showcases"]>;
  suggest(...args: OperationRequestArgs<"collectr-suggest">): Promise<OperationResponseMap["collectr-suggest"]>;
  trending(...args: OperationRequestArgs<"collectr-trending">): Promise<OperationResponseMap["collectr-trending"]>;
}
export { CollectrClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default CollectrClient;
