import os

from crawlora_shein import SheinClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with SheinClient(api_key=api_key) as client:
    countries = client.countries()
    print('countries', countries)
    categories = client.categories()
    print('categories', categories)
