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
<summary>Снимка на началната страница</summary>

`static/workshop.webp` е оригинална снимка, създадена с вградения ImageGen.

> Use case: photorealistic-natural. Homepage photograph for a Bulgarian school project about Santa's Workshop. An editorial still life at a worn dark pine workbench in a small winter toy workshop. A hand-carved wooden toy horse, one neatly wrapped kraft-paper parcel with a dark red cotton ribbon, a small folded cream envelope with no writing, an evergreen cutting, and a few small wood shavings. Natural soft winter light from one side, subtly grainy 35 mm film look, authentic wood grain and paper, aged pine green, warm ivory, and restrained cranberry red. Compact landscape composition with the main objects centered to allow cropping to nearly square. Carefully observed and unposed, like a photograph in a craft magazine. No people, lettering, branding, watermark, glitter, artificial glow, collage, or digital illustration.

</details>
