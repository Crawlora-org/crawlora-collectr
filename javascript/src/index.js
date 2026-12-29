import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class CollectrClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-collectr-js/0.1.0" });
    this["filters"] = (...args) => this.request("collectr-filters", ...args);
    this["product"] = (...args) => this.request("collectr-product", ...args);
    this["search"] = (...args) => this.request("collectr-search", ...args);
    this["setAnalytics"] = (...args) => this.request("collectr-set-analytics", ...args);
    this["sets"] = (...args) => this.request("collectr-sets", ...args);
    this["showcase"] = (...args) => this.request("collectr-showcase", ...args);
    this["showcaseBanners"] = (...args) => this.request("collectr-showcase-banners", ...args);
    this["showcaseCategories"] = (...args) => this.request("collectr-showcase-categories", ...args);
    this["showcases"] = (...args) => this.request("collectr-showcases", ...args);
    this["suggest"] = (...args) => this.request("collectr-suggest", ...args);
    this["trending"] = (...args) => this.request("collectr-trending", ...args);
  }
}

export { CollectrClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default CollectrClient;
