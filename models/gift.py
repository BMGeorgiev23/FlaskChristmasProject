from abc import ABC, abstractmethod


class Gift(ABC):
    def __init__(self, gift_id, name, price):
        name = name.strip()
        if not name:
            raise ValueError("Въведете име на подаръка.")

        self.id = gift_id
        self.name = name
        self.price = price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        is_number = isinstance(value, (int, float))
        if not is_number or not 0 <= value < float("inf"):
            raise ValueError("Цената трябва да е неотрицателно число.")
        self.__price = value

    @abstractmethod
    def category(self):
        """Return the gift category."""

    @abstractmethod
    def production_time(self):
        """Return the number of hours needed to make the gift."""

    def describe(self):
        return f"{self.name} ({self.category()}) – {self.production_time()} ч."

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "category": self.category(),
        }

    def __str__(self):
        return self.describe()


class Toy(Gift):
    def __init__(self, gift_id, name, price, min_age):
        super().__init__(gift_id, name, price)
        if not isinstance(min_age, int) or min_age < 0:
            raise ValueError("Минималната възраст трябва да е 0 или повече.")
        self.min_age = min_age

    def category(self):
        return "Играчка"

    def production_time(self):
        return 3

    def to_dict(self):
        data = super().to_dict()
        data["min_age"] = self.min_age
        return data


class Book(Gift):
    def __init__(self, gift_id, name, price, pages):
        super().__init__(gift_id, name, price)
        if not isinstance(pages, int) or pages < 1:
            raise ValueError("Въведете поне една страница за книгата.")
        self.pages = pages

    def category(self):
        return "Книга"

    def production_time(self):
        return 1 + self.pages // 100

    def to_dict(self):
        data = super().to_dict()
        data["pages"] = self.pages
        return data


class Sweet(Gift):
    def __init__(self, gift_id, name, price, weight_g):
        super().__init__(gift_id, name, price)
        is_number = isinstance(weight_g, (int, float))
        if not is_number or not 0 < weight_g < float("inf"):
            raise ValueError("Теглото трябва да е положително число.")
        self.weight_g = weight_g

    def category(self):
        return "Сладкиш"

    def production_time(self):
        return 0.5

    def to_dict(self):
        data = super().to_dict()
        data["weight_g"] = self.weight_g
        return data


class Coal(Gift):
    def __init__(self):
        super().__init__(0, "Въглен", 0)

    def category(self):
        return "Въглен"

    def production_time(self):
        return 0.1


GIFT_TYPES = {
    "Играчка": Toy,
    "Книга": Book,
    "Сладкиш": Sweet,
}
