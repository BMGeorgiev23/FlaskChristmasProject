# Работилницата на Дядо Коледа

**Bojidar Georgiev**

Flask приложение за каталог с подаръци, списък с деца, коледни писма и отчет за работилницата. Данните се пазят в `data/workshop.json` и се зареждат при стартиране.

## Стартиране в PyCharm

1. Отворете папката, в която се намира `app.py`. Нужен е Python 3.10 или по-нов.
2. При първоначална настройка изпълнете командите по-долу в Git CMD от същата папка.

   ```cmd
   python -m venv .venv
   call .venv\Scripts\activate.bat
   python -m pip install -r requirements.txt
   ```

3. Изберете `.venv\Scripts\python.exe` като интерпретатор в PyCharm. Стартирайте `app.py` и отворете [http://127.0.0.1:5000](http://127.0.0.1:5000).

Интернет е нужен за първоначалното инсталиране на Flask. След това приложението и всичките му ресурси работят локално. За проверка на моделите стартирайте `test_models.py` в PyCharm или изпълнете `python test_models.py`.

## Къде е ООП в проекта

| Принцип | Файл и клас | Пример |
| --- | --- | --- |
| Абстракция | `Gift` в `models/gift.py` и `Workshop` в `models/workshop.py` | `Gift` задава абстрактните методи `category()` и `production_time()`. `Workshop.report()` скрива изчисленията на отчета. |
| Енкапсулация | `Gift` в `models/gift.py`, `Child` в `models/child.py` и `JsonStorage` в `models/storage.py` | Цената, поведението и желанията са частни. Setter методите на `price` и `age` валидират стойностите. `Child.wishes` връща копие на списъка. `JsonStorage` пази пътя до файла вътрешно. |
| Наследяване | `models/gift.py`, `Toy`, `Book`, `Sweet`, `Coal` | Четирите класа наследяват `Gift`. Използват `super()` в конструкторите, а класовете с допълнителни полета го използват и в `to_dict()`. |
| Полиморфизъм | `Workshop` в `models/workshop.py` и `Gift` в `models/gift.py` | Каталогът и отчетът извикват `category()` и `production_time()` върху различните видове подаръци. `Gift.__str__()` използва общия метод `describe()`. |

Моделите в `models/` проверяват входните данни и съдържат правилата. Flask контролерите в `controllers/` приемат заявките и извикват моделите. Jinja шаблоните в `templates/` показват резултатите. Общото оформление и локалните ресурси са в `static/`.

## Демонстрация

Файлът в архива съдържа 5 измислени деца и 8 подаръка. В началния отчет се виждат 15.2 часа и обща стойност 116.4. Отворете Рая, за да покажете избраните ѝ подаръци и възрастовото ограничение за комплекта за строене. Отворете Никола, запишете добро дело и се върнете в отчета, за да покажете как въгленът се заменя с подаръците от писмото му. След рестарт точките и желанията остават записани.

<details>
<summary>Илюстрация и шрифтове</summary>

`static/workshop_drawing.webp` е рисунка с мастило, създадена с вградения ImageGen. [Bona Nova](https://github.com/google/fonts/tree/main/ofl/bonanova) и [Commissioner](https://github.com/google/fonts/tree/main/ofl/commissioner) се зареждат от `static/fonts/`. Лицензите им са приложени в същата папка.

> Use case: illustration-story. A compact, isolated spot drawing for a Bulgarian Christmas workshop website: a small twine-tied parcel and a blank folded envelope with a single rust-red wax seal, beside a bent sprig of spruce. Render it as a hand-drawn ink-and-pencil illustration in a vintage craft notebook, with dark pine-green lines, visible variation in pen pressure, crosshatching on folds and needles, restrained rust accent on the seal only. Clear silhouettes, loose unruled edges, no photographic texture or pixel grain. Vertical-ish three-quarter arrangement with generous open spaces between the strokes. True transparent background. No text, letters, labels, frame, people, cartoon faces, glitter, shadows on a background, or watermark. Intended as a modest decorative accent beside utilitarian Bulgarian UI text.

Декоративните клонки в полетата са в `static/winter_sprig.webp`, създадени с вградения ImageGen.

> Use case: illustration-story. One isolated botanical corner ornament for the margins of a Bulgarian Christmas workshop website. Draw two loosely crossing spruce tips with a small cluster of red rowan berries and a fine curling thread. Hand-inked antique botanical engraving, dark evergreen strokes with slightly uneven pen pressure, a little ochre in the twig, and restrained brick red in the berries. Airy asymmetrical arrangement that curves like a narrow L from upper right inward, with distinct small needles and no filled mass. True transparent background. No text, numbers, border, photograph, people, shading on a background, watermark, glitter, or frame. Intended as a quiet paper-margin ornament.

Зимните покриви на началната страница са в `static/winter_village.webp`, създадени с вградения ImageGen.

> Use case: illustration-story. A very wide, low decorative engraving of a little Bulgarian mountain village on a winter night. A handful of snow-covered Revival-era houses, sloping roofs and chimneys, one fir or two, simple sloping snow lines. The shapes form a sparse horizontal strip, roughly four times wider than tall, like the lower margin of a vintage Christmas postcard. Fine warm gold and pale ivory ink strokes with a hand-cut woodblock character, open interiors and sparse hatching, intended to be readable over deep forest green. True transparent background. No filled sky, no large moon, no text, no frame, no people, no 3D, no photographic texture, no watermark, no hard white halo. A quiet ornamental silhouette rather than a full scene.

</details>
