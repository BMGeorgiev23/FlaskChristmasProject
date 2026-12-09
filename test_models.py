import json
from pathlib import Path
from tempfile import TemporaryDirectory

from models.child import Child
from models.gift import Book, Coal, Gift, Sweet, Toy
from models.storage import JsonStorage
from models.workshop import Workshop


def expect_error(error_type, action, *args):
    try:
        action(*args)
    except error_type:
        return
    raise AssertionError(f"{action.__name__}: expected {error_type.__name__}")


def test_gifts():
    expect_error(TypeError, Gift, 1, "Подарък", 5)

    toy = Toy(1, "Влакче", 18, 7)
    book = Book(2, "Зимни приказки", 9.5, 200)
    sweet = Sweet(3, "Меденки", 4, 150)
    coal = Coal()
    gifts = [toy, book, sweet, coal]

    assert [gift.category() for gift in gifts] == [
        "Играчка", "Книга", "Сладкиш", "Въглен"
    ]
    assert [gift.production_time() for gift in gifts] == [3, 3, 0.5, 0.1]
    assert Book(4, "Книжка", 4, 199).production_time() == 2
    assert coal.price == 0
    assert toy.to_dict() == {
        "id": 1,
        "name": "Влакче",
        "price": 18,
        "category": "Играчка",
        "min_age": 7,
    }
    assert book.to_dict()["pages"] == 200
    assert sweet.to_dict()["weight_g"] == 150
    expect_error(ValueError, setattr, toy, "price", -1)
    expect_error(ValueError, setattr, toy, "price", float("nan"))
    assert toy.price == 18
    assert str(toy) == toy.describe()

    for gift in gifts:
        print(gift)


def test_child():
    expect_error(ValueError, Child, 1, "   ", 7, "София")
    expect_error(ValueError, Child, 1, "Мира", 0, "София")
    expect_error(ValueError, Child, 1, "Мира", 15, "София")

    child = Child(1, "Мира", 1, "София")
    child.age = 14
    expect_error(ValueError, setattr, child, "age", 14.5)
    assert child.age == 14
    assert child.behavior == 0
    assert child.is_nice

    child.add_bad_deed()
    assert child.behavior == -1
    assert not child.is_nice

    child.add_good_deed()
    assert child.behavior == 0
    assert child.is_nice


def test_wishes():
    child = Child(1, "Мира", 7, "София")
    toy = Toy(1, "Влакче", 18, 7)
    book = Book(2, "Зимни приказки", 9.5, 200)
    sweet = Sweet(3, "Меденки", 4, 150)

    expect_error(ValueError, child.add_wish, Toy(4, "Пъзел", 12, 8))
    assert child.wishes == []

    for gift in [toy, book, sweet]:
        child.add_wish(gift)

    expect_error(ValueError, child.add_wish, Book(5, "Снежен ден", 8, 80))

    wishes_copy = child.wishes
    wishes_copy.clear()
    assert child.wishes == [toy, book, sweet]
    assert child.to_dict()["wishes"] == [1, 2, 3]


def test_workshop_storage():
    with TemporaryDirectory() as folder:
        path = Path(folder) / "data" / "workshop.json"
        storage = JsonStorage(path)
        workshop = Workshop(storage)
        assert workshop.children == [] and workshop.gifts == []

        toy = workshop.add_gift("Играчка", "Влакче", 18, min_age=7)
        book = workshop.add_gift("Книга", "Зимни приказки", 9.5, pages=200)
        sweet = workshop.add_gift("Сладкиш", "Меденки", 4, weight_g=150)
        expect_error(ValueError, workshop.add_gift, "Друг", "Подарък", 5)
        saved_sweet = Workshop(storage).find_gift(sweet.id)
        assert saved_sweet.to_dict() == sweet.to_dict()

        child = workshop.add_child("Мира", 7, "София")
        assert workshop.find_child(child.id) is child
        assert Workshop(storage).find_child(child.id).name == "Мира"
        assert workshop.find_child(100) is None
        assert workshop.find_gift(100) is None

        child.add_bad_deed()
        child.add_wish(toy)
        child.add_wish(book)
        storage.save(workshop.children, workshop.gifts)

        saved = json.loads(path.read_text(encoding="utf-8"))
        assert saved["children"][0]["wishes"] == [toy.id, book.id]

        restored = Workshop(storage)
        restored_child = restored.find_child(child.id)
        assert restored_child.to_dict() == child.to_dict()
        assert restored_child.behavior == -1 and not restored_child.is_nice
        assert restored_child.wishes[0] is restored.find_gift(toy.id)
        assert restored_child.wishes[1] is restored.find_gift(book.id)
        assert [gift.to_dict() for gift in restored.gifts] == saved["gifts"]
        assert restored.add_child("Борис", 10, "Варна").id == child.id + 1
        new_book = restored.add_gift("Книга", "Зима", 8, pages=80)
        assert new_book.id == sweet.id + 1


def test_save_failure():
    with TemporaryDirectory() as folder:
        data_folder = Path(folder) / "data"
        workshop = Workshop(JsonStorage(data_folder / "workshop.json"))
        data_folder.write_text("Occupied path", encoding="utf-8")

        expect_error(OSError, workshop.add_child, "Мира", 7, "София")
        assert workshop.children == []


if __name__ == "__main__":
    test_gifts()
    test_child()
    test_wishes()
    test_workshop_storage()
    test_save_failure()
    print("All model and storage checks passed.")
