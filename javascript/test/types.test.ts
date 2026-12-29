import { CollectrClient } from "../src/index.js";

const client = new CollectrClient({ apiKey: "test-key" });
void client.product({"id": 1});
void client.request("collectr-product", {"id": 1});
const streamResponse: Promise<Response> = client.request("collectr-product", {"id": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("collectr-product", {"id": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.product({"id": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("collectr-product", {"id": 1}, { responseType: "text" });
const rawText: Promise<string> = client.request("collectr-product", {"id": 1}, { responseType: "text" });
void rawText;


void client.filters();
void client.request("collectr-filters");
// @ts-expect-error The selected operation requires its documented params.
void client.product();
