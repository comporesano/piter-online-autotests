from playwright.sync_api import Page, expect


class PiterOnlinePage:

    def __init__(self, page: Page) -> None:
        self.page = page

    def fill_address(self, street: str, house: str) -> None:
        """Filing form adress

        Args:
            street (str): street value(Lugovaya st.)
            house (str): house value(33/1)
        """
        # Input street
        street_input = self.page.locator("input[placeholder*='Введите улицу']")
        street_input.clear()
        expect(street_input).to_be_visible(timeout=10000)
        street_input.type(street, delay=100)
        # Wait for dropdown
        dropdown = self.page.locator("[role='listbox'], [role='menu'], div.dropdown-options")
        try:
            expect(dropdown).to_be_visible(timeout=5000)
        except Exception:
            # If no dropdown appears, press Enter and continue
            street_input.press("Enter")
        else:
            # Try to find and click the option
            option_found = False
            options = self.page.locator("div[role='option'], li[role='option'], .suggestion-item")
            for i in range(min(options.count(), 10)):
                option_text = options.nth(i).inner_text(timeout=2000)
                # Case sentivity contains check
                if street.lower() in option_text.lower():
                    options.nth(i).click()
                    option_found = True
                    break
            if not option_found and options.count() > 0:
                # Click first option as fallback
                options.first.click()
        # Fill house number
        house_input = self.page.locator("input[placeholder*='Дом']")
        # Wait for house input to be ready
        self.page.wait_for_timeout(1000)
        house_input.fill(house)
        house_input.press("Enter")

    def fill_contacts(self, address: str, phone: str, provider: str) -> None:
        """Filling form contacts

        Args:
            name (str): name value(Ivan)
            phone (str): phone value(+79999999999)
            provider (str): provider value(MTC)
        """
        # Fill phone value
        self.page.fill("input[placeholder*='+7 (']", phone)
        # Fill address value
        self.page.fill("input[placeholder*='Адрес']", address)
        # Fill provider
        provider_input = self.page.locator("input[placeholder*='Провайдер']")
        provider_input.click()
        provider_input.fill(provider)
        # Wait for options to appear
        self.page.wait_for_timeout(2000)
        # Find and click provider option
        provider_option = self.page.locator(f"div[role='option']:has-text('{provider}')")
        # Используем более короткий timeout
        if provider_option.count() > 0 and provider_option.first.is_visible(timeout=2000):
            provider_option.first.click()
        else:
            # Ищем все опции
            all_options = self.page.locator("div[role='option']")
            # Проверяем, есть ли опции
            if all_options.count() > 0:
                # Кликаем по первой видимой опции
                all_options.first.click(timeout=5000)
            else:
                # Если опций нет, просто нажимаем Enter
                provider_input.press("Enter")
                self.page.wait_for_timeout(1000)

    def submit_contacts_form(self) -> None:
        """Submit button form"""
        self.page.click("button:has-text('Отправить заявку')")

    def submit_search_tariffs_form(self) -> None:
        """Submit button form"""
        button = self.page.locator("button[name='show_tariffs']")
        expect(button).to_be_visible(timeout=10000)
        self.page.wait_for_timeout(1000)
        button.click(force=True, timeout=10000)

    def success_popup_visible(self) -> None:
        """Expect success popup"""
        self.page.wait_for_timeout(4000)
        possible_texts = [
            "Заявка в работе!",
            "Заявка отправляется",
        ]

        found = False
        for text in possible_texts:
            try:
                locator = self.page.locator(f"text={text}")
                if locator.is_visible(timeout=3000):
                    found = True
                    break
            except Exception:
                continue
        if not found:
            raise AssertionError("Not found form sending confirmation")

    def compare_search_form_data(self, street: str, house: str) -> None:
        """Compare initial data and search form data

        Args:
            street (str): compared street value
            house (str): compared house value
        """
        street_value = self.page.locator("input[placeholder*='Введите улицу']").input_value()
        house_value = self.page.locator("input[placeholder*='Дом']").input_value()
        assert street.lower() in street_value.lower(), f"Street not found - {street_value}"
        assert house_value == house, f"House set incorrectly: {house_value}"

    def change_region(self, region_name: str) -> None:
        """Changing global region - click directly on search result"""
        # Click on region button
        self.page.click("a[href='/select-region']")
        # Search target region
        self.page.wait_for_selector(
            "input[placeholder*='город или регион']", timeout=8000
        )
        search_input = self.page.get_by_placeholder("Введите город или регион")
        search_input.fill(region_name)
        self.page.wait_for_timeout(2500)

        # SPB event
        if region_name == "Санкт-Петербург":
            all_spb_elements = self.page.locator(f"text={region_name}")
            if all_spb_elements.count() > 1:
                all_spb_elements.nth(1).click(timeout=8000, force=True)
            else:
                all_spb_elements.first.click(timeout=8000, force=True)
        else:
            self.page.click(f"text={region_name}", timeout=8000, force=True)
        self.page.wait_for_timeout(6000)
        if "/select-region" in self.page.url:
            self.page.keyboard.press("Escape")
            self.page.wait_for_timeout(5000)

    def compare_region(self, region_name: str) -> None:
        """Compare region with actual data"""
        self.page.wait_for_timeout(4000)
        selectors_to_try = [
            "a[href='/select-region']",
            "[href='/select-region']",
            "a:has-text('Санкт-Петербург')",
            "a:has-text('Ленинградская область')",
            ".RegionSelector_region-name-text__NCXje",
            "button:has-text('Выбор региона')",
        ]
        for selector in selectors_to_try:
            elements = self.page.locator(selector)
            if elements.count() > 0 and elements.first.is_visible(timeout=3000):
                button = elements.first
                button_text = button.inner_text(timeout=2000)
                len_obl_cities = [
                    "Павловск",
                    "Бокситогорск",
                    "Выборг",
                    "Гатчина",
                    "Кингисепп",
                    "Кириши",
                    "Кировск",
                    "Лодейное Поле",
                    "Луга",
                    "Подпорожье",
                    "Приозерск",
                    "Светогорск",
                    "Сланцы",
                    "Сосновый Бор",
                    "Тихвин",
                    "Тосно",
                    "Шлиссельбург",
                ]
                if region_name in len_obl_cities:
                    if "Ленинградская область" in button_text:
                        return
                    else:
                        raise AssertionError(
                            f"For ЛО city '{region_name}' expected 'Ленинградская область', got: '{button_text}'"
                        )
                elif region_name == "Санкт-Петербург":
                    if "Санкт-Петербург" in button_text:
                        return
                    else:
                        raise AssertionError(
                            f"Expected 'Санкт-Петербург', got: '{button_text}'"
                        )
                else:
                    if region_name in button_text:
                        return
                    else:
                        raise AssertionError(
                            f"Expected '{region_name}' in button, got: '{button_text}'"
                        )
        current_url = self.page.url
        if region_name.lower() in current_url.lower():
            return
        raise AssertionError(f"Could not verify region '{region_name}'")

    def verify_seo_data(
        self, expected_title: str | None = None, expected_h1: str | None = None
    ) -> dict:
        """Verify SEO data of the page

        Args:
            expected_title: Expected page title (optional)
            expected_h1: Expected H1 text (optional)

        Returns:
            Dictionary with SEO data and verification results
        """
        seo_data = {}
        # Get page title
        title = self.page.title()
        seo_data["title"] = title
        # Get H1
        h1_elements = self.page.locator("h1")
        if h1_elements.count() > 0:
            h1_text = h1_elements.first.inner_text()
            seo_data["h1"] = h1_text
        else:
            seo_data["h1"] = None
        # Get meta description
        meta_description = self.page.locator("meta[name='description']")
        if meta_description.count() > 0:
            seo_data["description"] = meta_description.first.get_attribute("content")
        else:
            seo_data["description"] = None
        # Get canonical URL
        canonical = self.page.locator("link[rel='canonical']")
        if canonical.count() > 0:
            seo_data["canonical"] = canonical.first.get_attribute("href")
        else:
            seo_data["canonical"] = None
        # Verification
        seo_data["verifications"] = {}
        if expected_title:
            seo_data["verifications"]["title"] = expected_title in title
            if not seo_data["verifications"]["title"]:
                print(
                    f"Title verification failed. Expected to contain: '{expected_title}', Actual: '{title}'"
                )
        if expected_h1:
            # Исправлено: проверяем что h1 не None и делаем проверку
            h1_value = seo_data.get("h1")
            if h1_value is None:
                seo_data["verifications"]["h1"] = False
                print("H1 verification failed. No H1 found on page.")
            else:
                seo_data["verifications"]["h1"] = expected_h1 in h1_value
                if not seo_data["verifications"]["h1"]:
                    print(
                        f"H1 verification failed. Expected to contain: '{expected_h1}', Actual: '{h1_value}'"
                    )
        # Basic SEO checks
        seo_data["verifications"]["has_title"] = bool(title and len(title) > 0)
        seo_data["verifications"]["has_h1"] = bool(seo_data["h1"])
        seo_data["verifications"]["has_description"] = bool(seo_data["description"])
        seo_data["verifications"]["title_length"] = len(title)
        seo_data["verifications"]["description_length"] = len(
            seo_data["description"] or ""
        )
        # Print SEO summary
        print("\nSEO Data Summary:")
        print(f"Title: {title[:80]}{'...' if len(title) > 80 else ''}")
        print(f"H1: {seo_data['h1']}")
        print(
            f"Description: {(seo_data['description'] or '')[:100]}",
            f"{'...' if len(seo_data['description'] or '') > 100 else ''}"
        )
        print(f"Canonical: {seo_data['canonical']}")
        return seo_data
