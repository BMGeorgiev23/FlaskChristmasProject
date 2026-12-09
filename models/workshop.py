from copy import copy
from datetime import date
from threading import Lock

from models.child import Child
from models.gift import GIFT_TYPES


class Workshop:
    def __init__(self, storage):
        self.__storage = storage
        self.__lock = Lock()
        self.children, self.gifts = storage.load()

    @staticmethod
    def days_until_christmas(today=None):
        if today is None:
            today = date.today()

        christmas = date(today.year, 12, 25)
        if today > christmas:
            christmas = date(today.year + 1, 12, 25)

        return (christmas - today).days

    @property
    def gift_categories(self):
        return list(GIFT_TYPES)

    def gift_catalog(self, category=None):
        rows = []
        for gift in self.gifts:
            gift_category = gift.category()
            if category and gift_category != category:
                continue

            rows.append({
                "name": gift.name,
                "category": gift_category,
                "price": gift.price,
                "production_hours": gift.production_time(),
            })
        return rows

    def add_child(self, name, age, city):
        with self.__lock:
            child_id = self._next_id(self.children)
            child = Child(child_id, name, age, city)
            self.__storage.save(self.children + [child], self.gifts)
            self.children.append(child)
            return child

    def add_gift(self, category, name, price, **details):
        gift_class = GIFT_TYPES.get(category)
        if gift_class is None:
            raise ValueError("Изберете вид подарък от каталога.")

        with self.__lock:
            gift_id = self._next_id(self.gifts)
            gift = gift_class(gift_id, name, price, **details)
            self.__storage.save(self.children, self.gifts + [gift])
            self.gifts.append(gift)
            return gift

    def find_child(self, child_id):
        for child in self.children:
            if child.id == child_id:
                return child
        return None

    def find_gift(self, gift_id):
        for gift in self.gifts:
            if gift.id == gift_id:
                return gift
        return None

    def record_deed(self, child_id, deed_type):
        with self.__lock:
            child = self.find_child(child_id)
            if child is None:
                return None

            if deed_type == "good":
                change_score = Child.add_good_deed
            elif deed_type == "bad":
                change_score = Child.add_bad_deed
            else:
                raise ValueError("Изберете добро или лошо дело.")

            # Keep the current score until the new score is saved.
            updated_child = copy(child)
            change_score(updated_child)
            children = [
                updated_child if item is child else item
                for item in self.children
            ]
            self.__storage.save(children, self.gifts)
            change_score(child)
            return child

    @staticmethod
    def _next_id(items):
        return max((item.id for item in items), default=0) + 1
