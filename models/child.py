class Child:
    MAX_WISHES = 3

    def __init__(self, child_id, name, age, city, behavior=0):
        name = name.strip()
        if not name:
            raise ValueError("Въведете име на детето.")

        self.id = child_id
        self.name = name
        self.age = age
        self.city = city
        self.__behavior = behavior
        self.__wishes = []

    @property
    def age(self):
        return self._age

    @age.setter
    def age(self, value):
        if not isinstance(value, int) or not 1 <= value <= 14:
            raise ValueError("Възрастта трябва да е между 1 и 14 години.")
        self._age = value

    @property
    def behavior(self):
        return self.__behavior

    @property
    def is_nice(self):
        return self.__behavior >= 0

    @property
    def wishes(self):
        return self.__wishes.copy()

    @property
    def wish_count(self):
        return len(self.__wishes)

    def add_good_deed(self):
        self.__behavior += 1

    def add_bad_deed(self):
        self.__behavior -= 1

    def can_wish_for(self, gift):
        return self.age >= getattr(gift, "min_age", 0)

    def add_wish(self, gift):
        self._validate_wish(gift, self.wish_count)
        self.__wishes.append(gift)

    def replace_wishes(self, gifts):
        new_wishes = []
        for gift in gifts:
            self._validate_wish(gift, len(new_wishes))
            new_wishes.append(gift)
        self.__wishes = new_wishes

    def _validate_wish(self, gift, wish_count):
        if wish_count >= self.MAX_WISHES:
            raise ValueError("Можете да изберете най-много 3 подаръка.")

        if not self.can_wish_for(gift):
            raise ValueError(
                f"{gift.name} е за деца на {gift.min_age} или повече години."
            )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "city": self.city,
            "behavior": self.behavior,
            "wishes": [gift.id for gift in self.wishes],
        }
