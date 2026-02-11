import pytest
import os
from datetime import datetime
from playwright.sync_api import Page


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Create test report with screenshots on failure"""
    outcome = yield
    rep = outcome.get_result()
    if rep.when == "call" and rep.failed:
        # Get the page object from the test
        page = None
        # Try to find page in function arguments
        for arg in item.funcargs.values():
            if isinstance(arg, Page):
                page = arg
                break
        # Try to find page in class instance
        if not page:
            for arg in item.funcargs.values():
                if hasattr(arg, "page"):
                    page = arg.page
                    break
        if not page:
            return
        # Create screenshots directory
        screenshots_dir = "test_results/screenshots"
        os.makedirs(screenshots_dir, exist_ok=True)
        # Generate filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        test_name = item.name.replace("[", "_").replace("]", "_")
        filename = f"{screenshots_dir}/{test_name}_{timestamp}.png"
        # Take screenshot
        try:
            page.screenshot(path=filename, full_page=True)
            print(f"\nScreenshot saved: {filename}")
        except Exception as e:
            print(f"\nFailed to save screenshot: {e}")


def pytest_html_report_title(report):
    """Set HTML report title"""
    report.title = "Piter Online Test Report"


def pytest_configure(config):
    """Configure pytest"""
    # Create results directory
    os.makedirs("test_results", exist_ok=True)
    # Configure HTML report if option is set
    if hasattr(config.option, "htmlpath"):
        config.option.htmlpath = "test_results/report.html"
    # Configure JUnit XML report if option is set
    if hasattr(config.option, "junitxml"):
        config.option.junitxml = "test_results/junit.xml"


@pytest.hookimpl(trylast=True)
def pytest_sessionfinish(session, exitstatus):
    """Actions after test session finishes"""
    print("\n" + "=" * 60)
    print("TEST SESSION COMPLETE")
    print("=" * 60)
    # Count results
    passed = failed = skipped = 0
    if hasattr(session, "testscollected"):
        for test in session.items:
            if hasattr(test, "testresult"):
                if test.testresult == "passed":
                    passed += 1
                elif test.testresult == "failed":
                    failed += 1
                elif test.testresult == "skipped":
                    skipped += 1
    print(f"Total tests: {passed + failed + skipped}")
    print(f"Passed: {passed}")
    print(f"Failed: {failed}")
    print(f"Skipped: {skipped}")
    print("=" * 60)
