from playwright.sync_api import sync_playwright

def run(playwright):
    browser = playwright.chromium.launch()
    page = browser.new_page()
    page.goto("http://example.com")
    print(page.title())
    browser.close()


if __name__ == '__main__':
    with sync_playwright() as p:
        run(p)
