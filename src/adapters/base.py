from abc import ABC, abstractmethod
import pandas as pd


class DatabaseAdapter(ABC):
    @abstractmethod
    def fetch_data(self) -> pd.DataFrame:
        """Must return a Pandas DataFrame matching the Universal Schema."""
        pass
