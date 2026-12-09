import json
from pathlib import Path
from tempfile import NamedTemporaryFile

from models.child import Child
from models.gift import GIFT_TYPES


class JsonStorage:
    def __init__(self, path):
        self.__path = Path(path)

    def load(self):
        try:
            with self.__path.open(encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            return [], []

        gifts = [self._load_gift(item) for item in data["gifts"]]
        gifts_by_id = {gift.id: gift for gift in gifts}
        children = [
            self._load_child(item, gifts_by_id) for item in data["children"]
        ]
        return children, gifts

    def save(self, children, gifts):
        data = {
            "gifts": [gift.to_dict() for gift in gifts],
            "children": [child.to_dict() for child in children],
        }
        self.__path.parent.mkdir(parents=True, exist_ok=True)

        # Replace the saved file only after the new JSON is fully written.
        temporary_file = NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=self.__path.parent, delete=False
        )
        temporary_path = Path(temporary_file.name)
        try:
            with temporary_file:
                json.dump(data, temporary_file, ensure_ascii=False, indent=2)
                temporary_file.write("\n")
            temporary_path.replace(self.__path)
        finally:
            temporary_path.unlink(missing_ok=True)

    @staticmethod
    def _load_gift(item):
        fields = item.copy()
        gift_class = GIFT_TYPES[fields.pop("category")]
        return gift_class(gift_id=fields.pop("id"), **fields)

    @staticmethod
    def _load_child(item, gifts_by_id):
        fields = item.copy()
        wish_ids = fields.pop("wishes", [])
        child = Child(child_id=fields.pop("id"), **fields)
        for gift_id in wish_ids:
            child.add_wish(gifts_by_id[gift_id])
        return child
