# Scrapy Spider для парсинга каталога освещения с divan.ru

Учебный проект по курсу "Python с нуля с помощью ChatGPT 2.0".  
Урок: PS05. Введение в Scrapy. Web Scraping.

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

## Запуск

### Сохранение в JSON
```bash
scrapy crawl light_spider -O lighting.json
```

### Сохранение в CSV
```bash
scrapy crawl light_spider -O lighting.csv
```

### Результат

После выполнения команды создастся файл с данными о товарах. При последнем запуске было собрано **49 товаров** с первой страницы каталога.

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

