from abc import ABC, abstractmethod

class DataAccessDao(ABC):
    @abstractmethod
    def get(self, id: int):
        pass
    @abstractmethod
    def get_all(self):
        pass
    @abstractmethod
    def create(self, object):
        pass
    @abstractmethod
    def update(self, object):
        pass
    @abstractmethod
    def delete(self, dni: int):
        pass
    
