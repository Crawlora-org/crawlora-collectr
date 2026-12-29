import { CollectrClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CollectrClient({ apiKey });

  const filters = await client.filters({  });
  console.log("filters", filters);
  const search = await client.search({ q: "charizard", category: 3 });
  console.log("search", search);
