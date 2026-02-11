import pytest
from playwright.sync_api import sync_playwright

from pages.piter_online_page import PiterOnlinePage


@pytest.mark.parametrize("run", range(5))
def test_seo_verification(run) -> None:
    """Test SEO data on main pages"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        target_page = PiterOnlinePage(page)
        # Test main page
        print("\nTesting main page SEO...")
        page.goto("https://piter-online.net/", wait_until="domcontentloaded")
        seo_data = target_page.verify_seo_data(
            expected_title="Питер Онлайн", expected_h1="Подключить интернет"
        )
        assert seo_data["verifications"]["has_title"], "Page should have title"
        assert seo_data["verifications"]["has_h1"], "Page should have H1"
        assert (
            len(seo_data["title"]) <= 120
        ), f"Title too long: {len(seo_data['title'])} chars"
        # Test tariffs page
        print("\nTesting tariffs page SEO...")
        page.goto("https://piter-online.net/tarify", wait_until="domcontentloaded")
        seo_data = target_page.verify_seo_data(
            expected_title="Тарифы", expected_h1="Тарифы"
        )
        print("\nSEO verification completed")
        browser.close()


@pytest.mark.parametrize("run", range(5))
def test_send_form_scenario(run) -> None:
    """Scenario for sending form with test data"""
    with sync_playwright() as p:
        # Initialize page data
        print(f"STAGE 1: init data run: {run}")
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-blink-features=AutomationControlled"]
        )
        page = browser.new_page()
        url = "https://piter-online.net/nalichie-provayderov-po-adresu"
        response = page.goto(url=url, wait_until="domcontentloaded", timeout=60000)
        target_page = PiterOnlinePage(page=page)
        # Check page responding correctly
        print(f"STAGE 2: check response from page - {url}")
        assert response is not None
        assert response.status == 200
        # Make page scenario
        address = "Тестовая линия 1"
        phone = "+79999999999"
        provider = "МТС"
        print(f"STAGE 3: fill out the form with data: {address=} {phone=} {provider=}")
        target_page.fill_contacts(address=address, phone=phone, provider=provider)
        target_page.submit_contacts_form()
        target_page.success_popup_visible()
        print("STAGES COMPLETE!")
        browser.close()


@pytest.mark.parametrize("run", range(5))
def test_region_and_search_tariffs_scenario(run) -> None:
    """Scenario for searching tariffs with test data"""
    with sync_playwright() as p:
        # Initialize page data
        print(f"STAGE 1: init data run: {run}")
        browser = p.chromium.launch(
            headless=True,
            args=["--disable-blink-features=AutomationControlled"]
        )
        page = browser.new_page()
        url = "https://piter-online.net/"
        response = page.goto(url=url, wait_until="domcontentloaded", timeout=60000)
        target_page = PiterOnlinePage(page=page)
        # Check page responding correctly
        print(f"STAGE 2: check response from page - {url}")
        assert response is not None
        assert response.status == 200
        # Check region automatically detect
        region = "Санкт-Петербург"
        print(f"STAGE 3: check automatically region detect - {region}")
        region_locator = page.locator(f"text={region}").first
        if not region_locator.is_visible(timeout=5000):
            raise Exception("Region did not detect correctly")
        print("STAGE 4: manually region change")
        target_page.change_region(region_name="Павловск")
        target_page.compare_region(region_name="Павловск")
        target_page.change_region(region_name=region)
        target_page.compare_region(region_name=region)
        if page.locator("text=Москва").first.is_visible(timeout=5000):
            print("✓ Регион успешно изменен на Москву")
        # Make page scenario
        street = "Пугачёва"
        house = "21"
        print(f"STAGE 5: fill out the form with data: {street=} {house=}")
        target_page.fill_address(street=street, house=house)
        print(f"STAGE 6: compare initial and form data: {street=} {house=}")
        target_page.compare_search_form_data(street=street, house=house)
        print("STAGE 7: submit search tariffs")
        target_page.submit_search_tariffs_form()
        print("STAGES COMPLETE!")
        browser.close()
