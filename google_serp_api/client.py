from requests import request, Response
from typing import TypedDict, Optional

from .default_headers import default_headers


def _to_query_value(value):
    # The API accepts only lowercase true/false
    if isinstance(value, bool):
        return 'true' if value else 'false'

    return value


def _build_query(params):
    query = []

    for name, value in params.items():
        if isinstance(value, (list, tuple, set)):
            # Without [] the API rejects a list that has one item
            key = name if name.endswith('[]') else f'{name}[]'
            query.extend((key, _to_query_value(item)) for item in value)
        else:
            query.append((name, _to_query_value(value)))

    query.append(('source', 'python_sdk'))

    return query


class GetSearchResultsParams(TypedDict, total=False):
    q: str
    location: Optional[str]
    uule: Optional[str]
    domain: Optional[str]
    gl: Optional[str]
    hl: Optional[str]
    lr: Optional[list]
    ludocid: Optional[str]
    lsig: Optional[str]
    kgmid: Optional[str]
    si: Optional[str]
    tbs: Optional[str]
    safe: Optional[str]
    filter: Optional[int]
    tbm: Optional[str]
    deviceType: Optional[str]
    start: Optional[int]
    num: Optional[int]


class GoogleSerpApi:
    api_url = "https://api.hasdata.com/scrape/google/serp"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def getSearchResults(
        self,
        params: GetSearchResultsParams,
        **kwargs
    ) -> Response:
        headers = {**default_headers, "x-api-key": self.api_key}

        kwargs.setdefault("timeout", 300)

        return request("GET", self.api_url, params=_build_query(params), headers=headers, **kwargs)
