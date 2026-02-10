from playwright.sync_api import Page, expect


class MainPage:
    URL = "https://piter-online.net/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        """Open main test page"""
        self.page.goto(self.URL)
