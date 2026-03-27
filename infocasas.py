from playwright.sync_api import sync_playwright
import pandas as pd
import csv

def main():
    with sync_playwright() as p:
        browser =  p.chromium.launch(headless=True)
        page = browser.new_page()
        pages = int(input('enter the number of pages to scrape: '))

        for i in range(1, pages+1):

            try:
                page.goto(f'https://webscraper.io/test-sites/e-commerce/static/computers/laptops?page={i}')
            except:
                print('Error')
            page.wait_for_timeout(7000)

            titles = page.get_by_role("heading").all()
            with open("laptops.csv", "a") as csvfile:
                write = csv.writer(csvfile)
                for title in titles:
                    laptop = title.locator("a.title").all_inner_texts()
                    if len(laptop) == 1:
                        write.writerow([laptop[0]])
        browser.close()
        
main()