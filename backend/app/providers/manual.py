import asyncio
import json
import os
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

from .interfaces import (
    CompanyFinancialDataProvider,
    GMPDataProvider,
    IPODataProvider,
    ListingDataProvider,
    SubscriptionDataProvider,
)


class ManualUnavailableProvider:
    priority = 1000
    enabled = True

    async def fetch(self, *args: Any, **kwargs: Any) -> None:
        return None

    async def health_check(self) -> bool:
        return True


class ManualIPOProvider(ManualUnavailableProvider, IPODataProvider):
    pass


class ManualSubscriptionProvider(ManualUnavailableProvider, SubscriptionDataProvider):
    pass


class ManualGMPProvider(ManualUnavailableProvider, GMPDataProvider):
    pass


class ManualListingProvider(ManualUnavailableProvider, ListingDataProvider):
    pass


class ManualCompanyFinancialProvider(ManualUnavailableProvider, CompanyFinancialDataProvider):
    pass


class ConfiguredIPOProvider(IPODataProvider):
    """Read IPO records from a configured JSON API without exposing its key."""

    priority = 10
    enabled = bool(os.getenv("IPO_API_URL") and os.getenv("IPO_API_KEY"))

    async def fetch(self) -> tuple[list[dict[str, Any]], str | None]:
        if not self.enabled:
            return [], "IPO_API_URL and IPO_API_KEY are not configured."

        url = os.environ["IPO_API_URL"]
        key = os.environ["IPO_API_KEY"]
        key_header = os.getenv("IPO_API_KEY_HEADER", "X-API-Key")
        request = Request(
            url,
            headers={"Accept": "application/json", key_header: key},
        )

        try:
            payload = await asyncio.to_thread(self._read_json, request)
        except HTTPError as error:
            return [], f"IPO provider rejected the request (HTTP {error.code})."
        except (URLError, TimeoutError):
            return [], "IPO provider could not be reached. Check IPO_API_URL."
        except json.JSONDecodeError:
            return [], "IPO provider returned non-JSON data. IPO_API_URL must point to its JSON API endpoint."

        if isinstance(payload, list):
            records = payload
        elif isinstance(payload, dict):
            records = payload.get("data", payload.get("results", []))
        else:
            records = []

        valid_records = [record for record in records if isinstance(record, dict)]
        if not valid_records:
            return [], "IPO provider returned no records. Check its API endpoint and response format."
        return valid_records, None

    @staticmethod
    def _read_json(request: Request) -> Any:
        with urlopen(request, timeout=15) as response:
            return json.load(response)
