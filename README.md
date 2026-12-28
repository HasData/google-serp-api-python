# Google SERP API for Python

Get Google search results as JSON with the [Google SERP API](https://hasdata.com/apis/google-serp-api?utm_source=github&utm_medium=syndication&utm_campaign=google-serp-api-python) from HasData: organic results, ads, AI Overview, People Also Ask, local results and more.

[Get an API key](https://app.hasdata.com/sign-up?utm_source=github&utm_medium=syndication&utm_campaign=google-serp-api-python) | [API documentation](https://docs.hasdata.com/apis/google-serp/serp?utm_source=github&utm_medium=syndication&utm_campaign=google-serp-api-python)

## Install

```bash
pip install google-serp-api
```

## Quick start

```python
from google_serp_api import GoogleSerpApi

client = GoogleSerpApi("YOUR_API_KEY")

response = client.getSearchResults({
    "q": "coffee",
    "location": "Austin,Texas,United States",
    "gl": "us",
})

for result in response.json()["organicResults"]:
    print(result["position"], result["title"], result["link"])
```

## Methods and parameters

| Method | What it does |
| --- | --- |
| `getSearchResults(params)` | Searches Google and returns a `requests.Response` with the parsed results page |

Parameters:

| Parameter | What it does |
| --- | --- |
| `q` | Required. Search query |
| `location` | Google canonical location, for example `Austin,Texas,United States` |
| `gl`, `hl` | Two-letter country and language codes |
| `lr` | List of result languages, for example `["lang_en"]` |
| `domain` | Google domain, for example `google.com` |
| `deviceType` | `desktop`, `mobile` or `tablet` |
| `tbm` | Search type, for example images or news |
| `tbs` | Advanced filters, such as the time range |
| `start`, `num` | Result offset and number of results per page |

All parameters are in the documentation: [Google SERP API](https://docs.hasdata.com/apis/google-serp/serp?utm_source=github&utm_medium=syndication&utm_campaign=google-serp-api-python).

## Response

Shortened:

```json
{
  "requestMetadata": {"id": "ef3b4340-5292-412a-9f49-01d97ef3c7f3", "status": "ok"},
  "searchInformation": {"totalResults": 209, "queryDisplayed": "coffee"},
  "organicResults": [
    {
      "position": 1,
      "title": "Coffee",
      "link": "https://en.wikipedia.org/wiki/Coffee",
      "source": "Wikipedia",
      "snippet": "Coffee is a beverage brewed from roasted, ground coffee beans. Dark-colored and bitter,..."
    },
    {
      "position": 2,
      "title": "What is coffee? - NCA",
      "link": "https://www.aboutcoffee.org/origins/what-is-coffee/",
      "source": "About Coffee - National Coffee Association",
      "snippet": "What is coffee made of? Learn about the coffee tree, its lifespan, how it produces coffee..."
    }
  ],
  "relatedQuestions": [
    {"question": "What did Ellie leave at Joel's grave?"},
    {"question": "Which organ is most affected by coffee?"}
  ]
}
```

## Errors

The client returns a `requests.Response` and does not raise on API errors, so check `status_code`:

- **401**: the API key is wrong.
- **422**: a parameter is missing or invalid. The `errors` list in the body names each field and the rule it broke.
- **429**: too many requests at the same time for your plan. Wait for a running request to finish, then try again.

```python
response = client.getSearchResults({})

if response.status_code != 200:
    print(response.status_code, response.text)
```

A request waits up to 300 seconds. To change that, pass `timeout=60` after the parameters.

## Free plan

The free plan includes 1,000 credits every month, no credit card required. See [plans and pricing](https://hasdata.com/prices?utm_source=github&utm_medium=syndication&utm_campaign=google-serp-api-python).

## License

MIT

HasData is an independent service and is not affiliated with, endorsed by, or sponsored by Google LLC. Google is a trademark of its respective owner.
