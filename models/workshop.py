from copy import copy
from datetime import date
from decimal import Decimal
from threading import Lock

from models.child import Child
from models.gift import GIFT_TYPES, Coal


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

    def overview(self):
        with self.__lock:
            without_wishes = [
                child for child in self.children if not child.wish_count
            ]
            return {
                "children": len(self.children),
                "gifts": len(self.gifts),
                "letters": len(self.children) - len(without_wishes),
                "pending_letters": without_wishes[:3],
            }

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

    def letter_choices(self, child, selected_ids=None):
        if selected_ids is None:
            selected_ids = [gift.id for gift in child.wishes]

        choices = []
        for gift in self.gifts:
            choices.append({
                "id": gift.id,
                "name": gift.name,
                "category": gift.category(),
                "selected": gift.id in selected_ids,
                "allowed": child.can_wish_for(gift),
                "min_age": getattr(gift, "min_age", 0),
            })
        return choices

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
            self._save_updated_child(child, updated_child)
            change_score(child)
            return child

    def write_letter(self, child_id, gift_ids):
        with self.__lock:
            child = self.find_child(child_id)
            if child is None:
                return None

            if len(gift_ids) != len(set(gift_ids)):
                raise ValueError("Изберете всеки подарък само веднъж.")

            gifts = []
            for gift_id in gift_ids:
                gift = self.find_gift(gift_id)
                if gift is None:
                    raise ValueError("Изберете подаръци от каталога.")
                gifts.append(gift)

            updated_child = copy(child)
            updated_child.replace_wishes(gifts)
            self._save_updated_child(child, updated_child)
            child.replace_wishes(gifts)
            return child

    def gifts_for(self, child):
        if child.is_nice:
            return child.wishes
        return [Coal()]

    def report(self):
        nice = []
        naughty = []
        gifts_by_child = {}
        assigned_gifts = []

        with self.__lock:
            for child in self.children:
                if child.is_nice:
                    nice.append(child)
                else:
                    naughty.append(child)

                gifts = self.gifts_for(child)
                gifts_by_child[child.id] = gifts
                assigned_gifts.extend(gifts)

        by_category = dict.fromkeys(self.gift_categories, 0)
        by_category[Coal().category()] = 0
        total_hours = Decimal(0)
        total_price = Decimal(0)

        for gift in assigned_gifts:
            category = gift.category()
            by_category[category] = by_category.get(category, 0) + 1
            total_hours += Decimal(str(gift.production_time()))
            total_price += Decimal(str(gift.price))

        return {
            "nice": nice,
            "naughty": naughty,
            "gifts_by_child": gifts_by_child,
            "total_gifts": len(assigned_gifts),
            "total_hours": total_hours,
            "total_price": total_price,
            "by_category": by_category,
        }

    def _save_updated_child(self, child, updated_child):
        children = [
            updated_child if item is child else item for item in self.children
        ]
        self.__storage.save(children, self.gifts)

    @staticmethod
    def _next_id(items):
        return max((item.id for item in items), default=0) + 1
