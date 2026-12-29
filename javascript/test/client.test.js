import test from "node:test";
import assert from "node:assert/strict";
import {
  CollectrClient, CrawloraClientError, CrawloraNetworkError,
  CrawloraServerError, groups, operations, operationCount
} from "../src/index.js";

const json = (data, status = 200, headers = {}) => new Response(JSON.stringify(data), {
  status, headers: { "content-type": "application/json", ...headers }
});

test("exports only this platform and exposes direct and grouped methods", async () => {
  const client = new CollectrClient({ apiKey: "test-key", fetch: async () => json({ ok: true }) });
  assert.equal(operationCount, Object.keys(operations).length);
  assert.deepEqual(Object.keys(groups), ["collectr"]);
  assert.equal(typeof client["product"], "function");
  assert.equal(typeof client["collectr"]["product"], "function");
});

test("serializes required query/path values, adds API key and platform User-Agent", async () => {
  let seen;
  const client = new CollectrClient({ apiKey: "secret", fetch: async (url, init) => {
    seen = { url: String(url), headers: init.headers };
    return json({ ok: true });
  } });
  await client.request("collectr-product", {"id": 1});
  assert.match(seen.url, /\/collectr\/product/);
  assert.equal(seen.headers["x-api-key"], "secret");
  assert.equal(seen.headers["user-agent"], "crawlora-collectr-js/0.1.0");
});

test("allows caller User-Agent override and response text mode", async () => {
  let seen;
  const client = new CollectrClient({ apiKey: "key", userAgent: "custom-agent", fetch: async (_url, init) => {
    seen = init.headers;
    return new Response("caption text", { headers: { "content-type": "text/plain" } });
  } });
  const result = await client.request("collectr-product", {"id": 1}, { responseType: "text" });
  assert.equal(seen["user-agent"], "custom-agent");
  assert.equal(result, "caption text");

  const rawFeed = "1~home|2~away\n";
  const autoClient = new CollectrClient({ fetch: async () => new Response(rawFeed, {
    headers: { "content-type": "text/plain" }
  }) });
  assert.equal(await autoClient.request("collectr-product", {"id": 1}), rawFeed);
});

test("maps API errors and retries server failures", async () => {
  let calls = 0;
  const client = new CollectrClient({ apiKey: "key", retries: 1, retryDelay: 0, fetch: async () => {
    calls++;
    return calls === 1 ? json({ msg: "try again" }, 503) : json({ ok: true });
  } });
  assert.deepEqual(await client.request("collectr-product", {"id": 1}), { ok: true });
  assert.equal(calls, 2);

  const bad = new CollectrClient({ fetch: async () => json({ msg: "bad input" }, 400) });
  await assert.rejects(bad.request("collectr-product", {"id": 1}), CrawloraClientError);
  const down = new CollectrClient({ fetch: async () => json({ msg: "down" }, 503) });
  await assert.rejects(down.request("collectr-product", {"id": 1}), CrawloraServerError);
});

test("reports timeout and caller cancellation as network errors", async () => {
  const hanging = (_url, { signal }) => new Promise((_resolve, reject) => {
    signal.addEventListener("abort", () => reject(new Error("aborted")), { once: true });
  });
  const timed = new CollectrClient({ timeout: 5, fetch: hanging });
  await assert.rejects(timed.request("collectr-product", {"id": 1}), CrawloraNetworkError);

  const controller = new AbortController();
  const aborted = new CollectrClient({ fetch: hanging });
  const pending = aborted.request("collectr-product", {"id": 1}, { signal: controller.signal });
  controller.abort();
  await assert.rejects(pending, CrawloraNetworkError);
});
