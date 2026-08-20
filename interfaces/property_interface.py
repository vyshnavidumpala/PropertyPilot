from abc import ABC, abstractmethod


class PropertyInterface(ABC):

    @abstractmethod
    def add_property(self):
        pass

    @abstractmethod
    def view_properties(self):
        pass

    @abstractmethod
    def search_property(self):
        pass

    @abstractmethod
    def update_property(self):
        pass

    @abstractmethod
    def delete_property(self):
        pass