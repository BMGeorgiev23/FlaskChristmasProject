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

    def add_good_deed(self):
        self.__behavior += 1

    def add_bad_deed(self):
        self.__behavior -= 1

    def add_wish(self, gift):
        if len(self.__wishes) >= self.MAX_WISHES:
            raise ValueError("Можете да изберете най-много 3 подаръка.")

        min_age = getattr(gift, "min_age", 0)
        if self.age < min_age:
            raise ValueError(
                f"{gift.name} е за деца на {min_age} или повече години."
            )

        self.__wishes.append(gift)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "age": self.age,
            "city": self.city,
            "behavior": self.behavior,
            "wishes": [gift.id for gift in self.wishes],
        }
