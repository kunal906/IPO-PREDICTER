from abc import ABC, abstractmethod
from typing import Any


class DataProvider(ABC):
    priority: int = 100
    enabled: bool = False

    @abstractmethod
    async def fetch(self, *args: Any, **kwargs: Any) -> Any:
        raise NotImplementedError

    async def health_check(self) -> bool:
        return self.enabled


class IPODataProvider(DataProvider):
    pass


class SubscriptionDataProvider(DataProvider):
    pass


class GMPDataProvider(DataProvider):
    pass


class ListingDataProvider(DataProvider):
    pass


class CompanyFinancialDataProvider(DataProvider):
    pass
