import os

from crawlora_collectr import CollectrClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with CollectrClient(api_key=api_key) as client:
    filters = client.filters()
    print('filters', filters)
    search = client.search(q='charizard', category=3)
    print('search', search)
