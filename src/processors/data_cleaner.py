# src/processors/data_cleaner.py
from abc import ABC, abstractmethod

class CleaningStrategy(ABC):
    @abstractmethod
    def clean(self, data):
        pass

class RemoveNullsStrategy(CleaningStrategy):
    def clean(self, data):
        return {k:v for k,v in data.items() if v is not None}
