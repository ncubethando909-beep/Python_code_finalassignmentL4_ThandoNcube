from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, brand, daily_rate, license_num, customer):
        # Encapsulation: Protected attributes
        self._brand = brand
        self._daily_rate = daily_rate
        self._license_num = license_num
        self._customer = customer

    @property
    def license_num(self):
        return self._license_num

    @abstractmethod
    def calculate_bill(self, days):
        """Mandatory polymorphic method"""
        pass

    def to_dict(self):
        return {
            "brand": self._brand, "rate": self._daily_rate,
            "license": self._license_num, "customer": self._customer,
            "type": self.__class__.__name__
        }