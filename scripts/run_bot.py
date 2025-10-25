import typer
from playwright.sync_api import sync_playwright
from bots.sites import example_site

def main(bot_name: str):
    with sync_playwright() as p:
        if bot_name == "example_site":
            example_site.run(p)
        else:
            print(f"Bot {bot_name} not found.")

if __name__ == "__main__":
    typer.run(main)
