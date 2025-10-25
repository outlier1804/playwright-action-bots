# playwright-action-bots

Web Automation & Scraping Starter

**What it proves:** You build reliable browser automations with logging, retries, and compliance.

## Highlights

* Headless/headed runs; robust selectors with retries & timeouts.
* Screenshot-on-fail, HAR capture, structured logs (JSON).
* Example “login → navigate → extract table → CSV” pipelines.
* CLI to schedule jobs; .env secrets pattern.

## Stack

* Python or TypeScript
* Playwright
* Tenacity (retries)
* Loguru/structlog
* Pandas
* Dockerfile + GitHub Actions

## Layout

```
playwright-action-bots/
  bots/
    sites/
      example_site.py
  conf/.env.example
  logs/ screenshots/ exports/
  scripts/run_bot.py
  tests/
  README.md
```

## MVP

* One site flow (auth → scrape → CSV).
* Resilient locator strategy and retry policy.
* CI running lint + a smoke test.

## Stretch

* Captcha fallback, rate-limit backoff, proxy support.
* Action bot (not just scrape): form submit + result verification.
