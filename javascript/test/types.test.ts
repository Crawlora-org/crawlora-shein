import { SheinClient } from "../src/index.js";

const client = new SheinClient({ apiKey: "test-key" });
void client.categoryFilters({"cat_id": "sample"});
void client.request("shein-category-filters", {"cat_id": "sample"});
const streamResponse: Promise<Response> = client.request("shein-category-filters", {"cat_id": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("shein-category-filters", {"cat_id": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.categoryFilters({"cat_id": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("shein-category-filters", {"cat_id": "sample", "country": "AD"}, { responseType: "text" });
const rawText: Promise<string> = client.request("shein-category-filters", {"cat_id": "sample"}, { responseType: "text" });
void rawText;


void client.brands();
void client.request("shein-brands");
// @ts-expect-error The selected operation requires its documented params.
void client.categoryFilters();
