import scrapy


class LightSpider(scrapy.Spider):
    """Spider для сбора информации об источниках освещения с divan.ru"""
    
    name = "light_spider"
    allowed_domains = ["divan.ru"]
    start_urls = ["https://www.divan.ru/category/svet"]
    
    def parse(self, response):
        """Основной метод парсинга страницы с товарами"""
        
        # ВНИМАНИЕ: Селекторы обновлены на основе актуальной структуры сайта (2024)
        # Используется стабильный селектор data-testid="product-card" для контейнеров карточек
        # Проверь актуальность через: scrapy shell "https://www.divan.ru/category/svet"
        
        # Находим все карточки товаров по стабильному атрибуту data-testid
        # Это самый надежный селектор, так как data-testid обычно не меняется
        products = response.css('div[data-testid="product-card"]')
        
        # Если не нашли по data-testid, пробуем альтернативные варианты
        if not products.getall():
            # Пробуем найти по структуре schema.org (itemscope)
            products = response.css('div[itemscope][itemtype*="schema.org/Offer"]')
        
        if not products.getall():
            # Пробуем найти по ссылкам на товары (fallback)
            products = response.css('a[href*="/product/"]').xpath('./ancestor::div[1]')
        
        # Если ничего не найдено, логируем предупреждение
        if not products.getall():
            self.logger.warning(
                "Не удалось найти карточки товаров. "
                "Проверь актуальность селекторов через scrapy shell"
            )
            return
        
        # Перебираем каждую карточку товара
        for product in products:
            # Извлечение названия товара
            # Используем itemprop="name" - это стабильный селектор из schema.org
            name = (
                product.css('div[itemprop="name"]::text').get() or
                product.css('*[itemprop="name"]::text').get() or
                product.css('a[href*="/product/"] div::text').get() or
                product.xpath('.//div[contains(@class, "Name_name")]//text()').get()
            )
            
            # Извлечение цены (визуально отображаемой)
            # ВАЖНО: meta[itemprop="price"] содержит другую цену (возможно, базовую)
            # Нужна визуально отображаемая цена, которая находится в div с классами MainInfo
            # Ищем элемент, который содержит полную цену (цифры + "руб"/"Р")
            
            # Сначала пробуем найти span или div с полным текстом цены
            # Ищем элементы, которые содержат и цифры, и "руб" или " Р"
            price_elements = product.xpath('.//*[contains(text(), "руб") or contains(text(), " Р")]')
            
            price = None
            for elem in price_elements:
                # Получаем весь текст элемента (включая дочерние узлы)
                full_text = elem.xpath('string(.)').get()
                if full_text and any(char.isdigit() for char in full_text):
                    # Нашли элемент с цифрами и "руб"/"Р"
                    price = full_text.strip()
                    break
            
            # Если не нашли, пробуем альтернативные варианты
            if not price:
                # Ищем в div с классами, содержащими "price" или "Price"
                price = (
                    product.xpath('.//div[contains(@class, "price") or contains(@class, "Price")]//text()[normalize-space()]').get() or
                    # Ищем в div с классами MainInfo
                    product.xpath('.//div[contains(@class, "MainInfo")]//span[contains(text(), "руб") or contains(text(), " Р")]/text()').get() or
                    # Fallback: ищем любой текст, содержащий цифры и "руб" или "Р"
                    product.xpath('.//text()[contains(., "руб") or contains(., " Р")]').get()
                )
            
            # Извлечение ссылки на карточку товара
            # Используем itemprop="url" из schema.org или обычную ссылку
            url = (
                product.css('link[itemprop="url"]::attr(href)').get() or
                product.css('a[href*="/product/"]::attr(href)').get() or
                product.xpath('.//a[contains(@href, "/product/")]/@href').get()
            )
            
            # Сборка полного URL
            if url:
                # Если ссылка относительная, делаем её абсолютной
                full_url = response.urljoin(url)
            else:
                full_url = None
            
            # Очистка данных от лишних пробелов и переносов строк
            if name:
                name = ' '.join(name.split())  # Убираем лишние пробелы и переносы
            if price:
                price = ' '.join(price.split())  # Убираем лишние пробелы
            
            # Возвращаем данные через yield (это генератор!)
            yield {
                'name': name if name else None,
                'price': price if price else None,
                'url': full_url
            }

