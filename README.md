<p align="center">
  <img src="static/workshop_drawing.webp" width="155" alt="Рисунка на писмо и коледен подарък">
</p>

# Работилницата на Дядо Коледа

**Bojidar Georgiev** · Индивидуален проект за 11. клас

Уеб приложение за подготовката на Коледа. В него се водят каталог с подаръци и списък с деца, записват се дела и желания и се изготвя отчет за работата на елфите.

[Стартиране](#setup) · [Демонстрация](#demo) · [MVC и ООП](#architecture) · [Маршрути](#routes) · [Проверки и предаване](#checks)

---

<a name="setup"></a>

## Стартиране на Windows

### 1. Отворете проекта

Нужни са **Python 3.10 или по-нов**, браузър и достъп до `pip` за първоначалната инсталация. Ако използвате GitHub, клонирайте хранилището от Git CMD или Command Prompt с акаунт, който има достъп до него.

```cmd
git clone https://github.com/BMGeorgiev23/FlaskChristmasProject.git
cd FlaskChristmasProject
```

Ако разполагате с архив, разархивирайте го и отворете терминал в папката с `app.py`. Проверете папката и версията на Python.

```cmd
dir app.py requirements.txt
python --version
```

### 2. Създайте среда и инсталирайте Flask

Изпълнете командите веднъж от същата папка. `requirements.txt` инсталира Flask 3.x, който включва Jinja2 като зависимост.

```cmd
python -m venv .venv
call .venv\Scripts\activate.bat
python -m pip install -r requirements.txt
python -m flask --version
```

В началото на реда в CMD трябва да се появи `(.venv)`, а последната команда да покаже версия на **Flask 3.x**. При празна работилница можете да [заредите демо данните](#demo-data) преди стартиране. След инсталацията сайтът работи локално, включително шрифтовете, картинките и скриптовете.

### 3. Стартирайте приложението

#### В CMD или Git CMD

Отворете терминал в папката с `app.py` и изпълнете командите за всяко стартиране.

```cmd
call .venv\Scripts\activate.bat
python app.py
```

Оставете терминала отворен. За спиране използвайте **Ctrl+C**. В PowerShell можете да стартирате директно с `.\.venv\Scripts\python.exe app.py`.

#### В PyCharm

1. Отворете папката с `app.py` чрез **File → Open**.
2. Изберете `.venv\Scripts\python.exe` чрез селектора за Python интерпретатор. При нужда изберете **Add Local Interpreter** и посочете съществуващата среда.
3. Натиснете десен бутон върху `app.py` и изберете **Run 'app'**. За спиране използвайте **Stop**.

Отворете **[http://127.0.0.1:5000](http://127.0.0.1:5000)** или адреса, показан в терминала.

<details>
<summary>Ако приложението не стартира</summary>

| Какво виждате | Какво да проверите |
| --- | --- |
| `python` не се разпознава | Проверете инсталацията на Python и отворете нов CMD. Ако разполагате с Python Launcher, проверете с `py -3 --version` и създайте средата с `py -3 -m venv .venv`. |
| `No module named 'flask'` | Активирайте `.venv` и повторете `python -m pip install -r requirements.txt`. В PyCharm изберете интерпретатора от същата среда. |
| `can't open file 'app.py'` | Проверете с `dir app.py` дали CMD е в корена на проекта. |
| Порт 5000 е зает | Спрете предишното стартиране в CMD или PyCharm. Можете да използвате `python -m flask --app app:create_app run --port 5001` и да отворите [http://127.0.0.1:5001](http://127.0.0.1:5001). |

</details>

<a name="demo"></a>

## Демонстрация

<a name="demo-data"></a>

### Зареждане на примерните данни

[`data/workshop.json`](data/workshop.json) е работният файл на приложението. В [`data/demo_workshop.json`](data/demo_workshop.json) има отделен комплект от **5 измислени деца и 8 подаръка** с различни възрасти, оценки за поведение и записани желания.

Ако работният файл е празен и искате примерите, спрете сървъра и изпълнете в CMD от папката с `app.py`.

```cmd
copy /-Y data\demo_workshop.json data\workshop.json
```

Потвърдете замяната на празния файл и стартирайте приложението. Ако вече имате свои записи, използвайте отделно копие на проекта за демонстрацията.

### Стъпки за представяне

| Стъпка | Какво да покажете | Какво трябва да се види |
| --- | --- | --- |
| **1. Начало** | Покажете обратното броене и общото меню. | С демо данните има 5 деца, 8 подаръка и 4 деца със записани желания. |
| **2. Каталог** | Изберете **Книга** от филтъра. Отворете **Добави подарък** и сменете вида. | Филтърът показва 3 книги. Във формата се сменя полето за минимална възраст, страници или тегло. |
| **3. Писмо** | Отворете профила на Рая и изберете **Напиши писмо**. | Двете ѝ записани желания са отбелязани. Комплектът за строене е недостъпен за нейната възраст. При избор на четири допустими подаръка формата показва грешка и запазва предишното писмо. |
| **4. Отчет** | Вижте отчета, после запишете **Добро дело** за Никола и се върнете в отчета. | Точките му се променят от −1 на 0. За него вече се изработват подаръците от писмото. Общите часове, стойността и броят на въглените се обновяват. |
| **5. Рестарт** | Спрете приложението и го стартирайте отново. | Обновените точки на Никола и записаните желания се зареждат от JSON. |

Очаквани числа при чистите демо данни и само едно добро дело за Никола.

| Показател | Начален отчет | След доброто дело |
| --- | ---: | ---: |
| Време за изработка | 15.2 ч. | 18.6 ч. |
| Обща стойност | 116.4 | 155.9 |
| Брой въглени | 2 | 1 |

<a name="architecture"></a>

## Архитектура и ООП

| Слой | Къде е | Отговорност |
| --- | --- | --- |
| **Model** | [`models/`](models/) | Валидира данните, обработва писмата и делата, изчислява отчета и записва JSON. |
| **View** | [`templates/`](templates/) | Представя резултатите в Jinja2 шаблони. Общото меню и съобщенията са в [`base.html`](templates/base.html). |
| **Controller** | [`controllers/`](controllers/) | Flask Blueprint-ите приемат GET и POST заявки, извикват модела и връщат изглед или пренасочване. |

[`app.py`](app.py) създава Flask приложението и регистрира трите Blueprint-а. [`models/__init__.py`](models/__init__.py) създава общия обект `workshop`. [`static/`](static/) съдържа CSS, шрифтовете, илюстрациите и локалния JavaScript за формите и навигацията.

### От бутона „Добро дело“ до обновения профил

```mermaid
sequenceDiagram
    participant B as Браузър
    participant C as child_controller
    participant W as Workshop
    participant S as JsonStorage
    participant D as workshop.json
    B->>C: POST /children/2/deed, type=good
    C->>W: record_deed(2, "good")
    W->>S: save(children, gifts)
    S->>D: Запис на обновените данни
    S-->>W: Записът е готов
    W-->>C: Обновеното дете
    C-->>B: Пренасочване към профила
    B->>C: GET /children/2
    C->>W: find_child(2)
    C-->>B: HTML от children/detail.html
```

`Child.add_good_deed()` отговаря за промяната на точките. `Workshop` запазва предишните точки, ако записът се провали. При запис на писмо в JSON се пазят идентификаторите на подаръците, които `JsonStorage` свързва отново с каталога при зареждане.

### Четирите принципа в кода

| Принцип | Файл и клас | Какво да покажете |
| --- | --- | --- |
| **Абстракция** | [`gift.py`](models/gift.py) · `Gift` и [`workshop.py`](models/workshop.py) · `Workshop` | `Gift` задава `category()` и `production_time()` като абстрактни методи. Директното създаване на `Gift` води до `TypeError`. `Workshop.report()` предоставя готов отчет на контролера. |
| **Енкапсулация** | [`gift.py`](models/gift.py) · `Gift`, [`child.py`](models/child.py) · `Child` и [`storage.py`](models/storage.py) · `JsonStorage` | `__price`, `__behavior` и `__wishes` са частни атрибути. Setter-ите на `price` и `age` вдигат `ValueError` при невалидни стойности. `wishes` връща копие на списъка, а `JsonStorage` пази пътя в `__path`. |
| **Наследяване** | [`gift.py`](models/gift.py) · `Toy`, `Book`, `Sweet`, `Coal` | Четирите класа наследяват `Gift` и използват `super().__init__()`. `Toy`, `Book` и `Sweet` добавят собствените си полета чрез `super().to_dict()`. |
| **Полиморфизъм** | [`workshop.py`](models/workshop.py) · `Workshop` и [`gift.py`](models/gift.py) · `Gift` | `gift_catalog()` и `report()` извикват `category()` и `production_time()` върху различни подаръци. `__str__()` използва общия метод `describe()`. |

| Вид | Поле или условие | Време за изработка |
| --- | --- | ---: |
| Играчка (`Toy`) | `min_age` | 3 ч. |
| Книга (`Book`) | `pages` | `1 + pages // 100` ч. |
| Сладкиш (`Sweet`) | `weight_g` | 0.5 ч. |
| Въглен (`Coal`) | По един за всяко дете с отрицателни точки. Цена 0. | 0.1 ч. |

<a name="routes"></a>

## Маршрути

| Метод | Път | Действие |
| --- | --- | --- |
| `GET` | `/` | Начална страница, обратно броене и обобщение на работилницата. |
| `GET` | `/gifts` | Каталог с филтриране чрез `?category=Книга`. |
| `GET`, `POST` | `/gifts/new` | Показва формата и записва нов подарък. |
| `GET` | `/children` | Списък с деца и връзки към профили и писма. |
| `GET`, `POST` | `/children/new` | Показва формата и записва ново дете. |
| `GET` | `/children/<id>` | Показва профила, точките и желанията на детето. |
| `POST` | `/children/<id>/deed` | Записва добро или лошо дело чрез `type=good` или `type=bad`. |
| `GET`, `POST` | `/children/<id>/letter` | Показва писмото и записва до три допустими желания. |
| `GET` | `/report` | Показва разпределението по деца и видове подаръци, общите часове и стойността. |

<a name="checks"></a>

## Проверки и предаване

### Тестове на моделите

С активна `.venv` изпълнете в CMD или стартирайте [`test_models.py`](test_models.py) в PyCharm.

```cmd
python test_models.py
```

Успешният тест завършва с `All model and storage checks passed.` Скриптът проверява наследниците на `Gift`, поведението, валидацията, записването и повторното зареждане от временен JSON файл.

### Защита и архив

- Покажете четирите принципа на ООП във файловете от таблицата и проследете заявката за добро дело.
- Проверете двата списъка в отчета, ограничението от три желания и възрастта между 1 и 14 години. Подгответе Flask предварително на лаптопа, на който ще представяте.
- За архива с проекта включете `README.md`, изходния код, `requirements.txt`, локалните ресурси и `data/workshop.json` с поне 5 деца и 8 подаръка. Изключете `.venv`/`venv`, `__pycache__`, `.git` и локалните настройки на PyCharm в `.idea`.

### Официална документация

- [Настройване на Python интерпретатор в PyCharm](https://www.jetbrains.com/help/pycharm/configuring-python-interpreter.html)
- [Команден интерфейс на Flask](https://flask.palletsprojects.com/en/stable/cli/)

<details>
<summary>Илюстрация и шрифтове</summary>

`static/workshop_drawing.webp` е рисунка с мастило, създадена с вградения ImageGen. [Bona Nova](https://github.com/google/fonts/tree/main/ofl/bonanova) и [Commissioner](https://github.com/google/fonts/tree/main/ofl/commissioner) се зареждат от `static/fonts/`. Лицензите им са приложени в същата папка.

> Use case: illustration-story. A compact, isolated spot drawing for a Bulgarian Christmas workshop website: a small twine-tied parcel and a blank folded envelope with a single rust-red wax seal, beside a bent sprig of spruce. Render it as a hand-drawn ink-and-pencil illustration in a vintage craft notebook, with dark pine-green lines, visible variation in pen pressure, crosshatching on folds and needles, restrained rust accent on the seal only. Clear silhouettes, loose unruled edges, no photographic texture or pixel grain. Vertical-ish three-quarter arrangement with generous open spaces between the strokes. True transparent background. No text, letters, labels, frame, people, cartoon faces, glitter, shadows on a background, or watermark. Intended as a modest decorative accent beside utilitarian Bulgarian UI text.

Декоративните клонки в полетата са в `static/winter_sprig.webp`, създадени с вградения ImageGen.

> Use case: illustration-story. One isolated botanical corner ornament for the margins of a Bulgarian Christmas workshop website. Draw two loosely crossing spruce tips with a small cluster of red rowan berries and a fine curling thread. Hand-inked antique botanical engraving, dark evergreen strokes with slightly uneven pen pressure, a little ochre in the twig, and restrained brick red in the berries. Airy asymmetrical arrangement that curves like a narrow L from upper right inward, with distinct small needles and no filled mass. True transparent background. No text, numbers, border, photograph, people, shading on a background, watermark, glitter, or frame. Intended as a quiet paper-margin ornament.

Зимните покриви на началната страница са в `static/winter_village.webp`, създадени с вградения ImageGen.

> Use case: illustration-story. A very wide, low decorative engraving of a little Bulgarian mountain village on a winter night. A handful of snow-covered Revival-era houses, sloping roofs and chimneys, one fir or two, simple sloping snow lines. The shapes form a sparse horizontal strip, roughly four times wider than tall, like the lower margin of a vintage Christmas postcard. Fine warm gold and pale ivory ink strokes with a hand-cut woodblock character, open interiors and sparse hatching, intended to be readable over deep forest green. True transparent background. No filled sky, no large moon, no text, no frame, no people, no 3D, no photographic texture, no watermark, no hard white halo. A quiet ornamental silhouette rather than a full scene.

</details>
