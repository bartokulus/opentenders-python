"""OpenTenders REST client. Python 3, no dependencies."""
import json
import os
import re
from urllib.parse import urlencode
from urllib.request import Request, HTTPRedirectHandler, build_opener


class _NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class OpenTenders:
    def __init__(self, key=None):
        self.key = key or os.environ["OPENTENDERS_API_KEY"]

    def get(self, endpoint, **params):
        if not re.fullmatch(r"[a-z-]+(?:/[\w:-]+)?", endpoint):
            raise ValueError("Expected endpoint such as tenders or stats")
        url = "https://opentendersapi.com/v1/" + endpoint
        if params:
            url += "?" + urlencode(params, doseq=True)
        request = Request(url, headers={"Authorization": "Bearer " + self.key, "User-Agent": "OpenTenders-Python/1"})
        with build_opener(_NoRedirect()).open(request, timeout=30) as response:
            return json.load(response)
