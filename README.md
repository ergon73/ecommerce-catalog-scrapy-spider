# Scrapy Spider для парсинга каталога освещения с divan.ru

Учебный проект по курсу "Python с нуля с помощью ChatGPT 2.0".  
Проект стартовал как задание **PS05. Введение в Scrapy. Web Scraping**, а эта версия — обновление для урока **PS06. Работа с данными и сохранение результатов**, где показывается экспорт собранных данных в CSV и другие форматы.

## Описание

Scrapy spider для сбора информации об источниках освещения с сайта [divan.ru](https://www.divan.ru/category/svet). Spider собирает данные о товарах из каталога и сохраняет их в структурированном виде (JSON/CSV).

### Собираемые данные

Для каждого товара извлекается:
- **Название** — полное наименование источника освещения
- **Цена** — актуальная цена товара
- **URL** — прямая ссылка на карточку товара

### Пример результата

```json
{
  "name": "Торшер Ральф Beige",
  "price": "13 990",
  "url": "https://www.divan.ru/product/torsher-ralf-beige"
}
```

## Технологии

- **Python** 3.11+
- **Scrapy** 2.13.4

## Установка

1. Клонировать репозиторий:
   ```bash
   git clone https://github.com/ergon73/ecommerce-catalog-scrapy-spider.git
   cd ecommerce-catalog-scrapy-spider
   ```

2. Создать виртуальное окружение:
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/macOS
   .venv\Scripts\activate     # Windows
   ```

3. Установить зависимости:
   ```bash
   pip install -r requirements.txt
   ```

## Использование

### Сохранение в JSON
```bash
scrapy crawl light_spider -O lighting.json
```

### Сохранение в CSV
```bash
scrapy crawl light_spider -O lighting.csv
```

### Сохранение в разных форматах
```bash
# CSV (для Excel и анализа)
scrapy crawl light_spider -O lighting.csv

# JSON (для API и приложений)
scrapy crawl light_spider -O lighting.json

# JSON Lines (для больших данных)
scrapy crawl light_spider -O lighting.jsonl
```

### Результат

После выполнения команды создастся файл с данными о товарах. При последнем запуске было собрано **49 товаров** с первой страницы каталога.

## Пример результата CSV

После запуска spider с флагом `-O lighting.csv` создаётся файл:

```csv
name,price,url
"Торшер Ральф Beige","13 990","https://www.divan.ru/product/torsher-ralf-beige"
"Люстра потолочная Arte Lamp Fiorato","8 490","https://www.divan.ru/product/lustra-potolochnaya-arte-lamp"
"Светильник настенный Favourite Lacrima","12 990","https://www.divan.ru/product/svetilnik-nastennyy-favourite"
"Бра Odeon Light Venga","4 590","https://www.divan.ru/product/bra-odeon-light"
"Настольная лампа Maytoni Torre","6 990","https://www.divan.ru/product/nastolnaya-lampa-maytoni"
```

Файл содержит три колонки:
- **name** — полное название источника освещения
- **price** — цена в рублях (только число)
- **url** — прямая ссылка на карточку товара

При последнем запуске собрано **49 товаров** с первой страницы каталога.

## Форматы экспорта

Scrapy поддерживает несколько форматов из коробки. Достаточно изменить расширение файла в команде.

### Сравнение форматов

| Формат | Команда | Применение | Размер |
|--------|---------|------------|--------|
| **CSV** | `scrapy crawl light_spider -O lighting.csv` | Таблицы, Excel, анализ данных | Малый |
| **JSON** | `scrapy crawl light_spider -O lighting.json` | API, вложенные структуры | Средний |
| **JSON Lines** | `scrapy crawl light_spider -O lighting.jsonl` | Большие данные, потоковая обработка | Средний |
| **XML** | `scrapy crawl light_spider -O lighting.xml` | Легаси системы | Большой |

### Флаги экспорта

- `-O` (uppercase) — **overwrite** (перезаписать файл при каждом запуске)
- `-o` (lowercase) — **append** (дописать данные в конец файла)

Для обновления данных используй `-O`.

### Когда использовать CSV

✅ **Используй CSV когда:**
- Нужно открыть данные в Excel или Google Sheets
- Данные имеют плоскую структуру (таблица)
- Важен малый размер файла
- Нужен импорт в БД или pandas

❌ **Не используй CSV когда:**
- Данные имеют вложенную структуру (массивы, объекты)
- Нужна строгая типизация данных
- Используются специальные символы в данных (запятые, переносы строк)

## О формате CSV

**CSV** (Comma-Separated Values) — текстовый формат для хранения табличных данных.

### Структура

CSV файл состоит из строк, где значения разделены запятыми:
- Первая строка — **заголовки** столбцов
- Остальные строки — **данные**

Пример:
```csv
name,price,url
"Диван угловой","45990","https://..."
"Кресло","12990","https://..."
```

### Преимущества CSV

- ✅ **Простота**: человекочитаемый формат
- ✅ **Совместимость**: открывается в любом редакторе и Excel
- ✅ **Размер**: малый размер файла (меньше чем JSON/XML)
- ✅ **Универсальность**: поддерживается всеми языками программирования
- ✅ **Анализ**: легко импортируется в pandas, SQL, BI-инструменты

### Кодировка

Scrapy автоматически использует **UTF-8** кодировку, поэтому русские буквы отображаются корректно в:
- Google Sheets (определяет автоматически)
- LibreOffice Calc (определяет автоматически)
- Excel (открывай через Data → From Text/CSV → UTF-8)

### Примеры использования

**Анализ данных с pandas:**
```python
import pandas as pd

# Загрузить CSV
df = pd.read_csv('lighting.csv')

# Статистика по ценам
print(df['price'].describe())

# Топ-5 самых дорогих товаров
top_5 = df.nlargest(5, 'price')
print(top_5[['name', 'price']])

# Средняя цена
avg_price = df['price'].mean()
print(f"Средняя цена: {avg_price:.0f} руб.")
```

**Импорт в SQLite:**
```python
import sqlite3
import csv

conn = sqlite3.connect('products.db')
cursor = conn.cursor()

# Создать таблицу
cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        name TEXT,
        price INTEGER,
        url TEXT
    )
''')

# Импортировать CSV
with open('lighting.csv', 'r', encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cursor.execute(
            'INSERT INTO products VALUES (?, ?, ?)',
            (row['name'], row['price'], row['url'])
        )

conn.commit()
conn.close()
```

## Структура проекта

```
ecommerce-catalog-scrapy-spider/
├── light_parser/              # Основной пакет проекта
│   ├── spiders/
│   │   └── light_spider.py   # Spider для парсинга
│   ├── items.py              # Определение структуры данных
│   ├── middlewares.py        # Middleware компоненты
│   ├── pipelines.py          # Pipeline для обработки данных
│   └── settings.py           # Настройки Scrapy
├── scrapy.cfg                 # Конфигурация проекта
├── requirements.txt          # Зависимости
└── README.md                 # Документация
```

## Используемые селекторы

Spider использует стабильные селекторы на основе структуры сайта:

- **Контейнер карточки**: `div[data-testid="product-card"]` (основной) или `div[itemscope][itemtype*="schema.org/Offer"]` (fallback)
- **Название**: `div[itemprop="name"]` (используется schema.org разметка)
- **Цена**: поиск по элементам, содержащим текст с цифрами и "руб"/"Р"
- **Ссылка**: `link[itemprop="url"]` или `a[href*="/product/"]`

## Проверка селекторов

Если spider не собирает данные, проверь актуальность селекторов:

```bash
scrapy shell "https://www.divan.ru/category/svet"
```

В интерактивном shell:
```python
# Проверка контейнеров карточек
products = response.css('div[data-testid="product-card"]')
print(f"Найдено карточек: {len(products.getall())}")

# Проверка первой карточки
if products.getall():
    first = products[0]
    name = first.css('div[itemprop="name"]::text').get()
    print(f"Название: {name}")
```

## Особенности реализации

- Использование стабильных селекторов (`data-testid`, `itemprop`) вместо динамических классов
- Fallback-механизм для поиска элементов при изменении структуры
- Обработка относительных URL через `response.urljoin()`
- Очистка данных от лишних пробелов и переносов строк
- Логирование предупреждений при отсутствии данных

## Настройки

В `light_parser/settings.py` настроены:
- User-Agent для имитации браузера
- Задержка между запросами (DOWNLOAD_DELAY = 1)
- Ограничение параллельных запросов (CONCURRENT_REQUESTS_PER_DOMAIN = 2)
- Отключение robots.txt (только для учебных целей!)

⚠️ **Важно**: В реальных проектах всегда проверяй `robots.txt` целевого сайта!

## Примечания

- Проект создан в учебных целях
- Селекторы могут устареть при изменении структуры сайта divan.ru
- Spider собирает данные только с первой страницы каталога (пагинация не реализована)
- Всегда соблюдай правила использования сайта и не перегружай сервер запросами

## Лицензия

Учебный проект в рамках курса "Python с нуля с помощью ChatGPT 2.0"

