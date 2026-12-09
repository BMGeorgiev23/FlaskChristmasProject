"""Models for Santa's Workshop."""

from pathlib import Path

from models.storage import JsonStorage
from models.workshop import Workshop


data_path = Path(__file__).resolve().parent.parent / "data" / "workshop.json"
workshop = Workshop(JsonStorage(data_path))
