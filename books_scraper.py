import requests
from bs4 import BeautifulSoup
import pandas as pd

all_books_data = []

for page_num in range(1, 51):

    url = f"https://books.toscrape.com/catalogue/page-{page_num}.html"
    response = requests.get(url)

    soup = BeautifulSoup(response.content, "html.parser")

    books = soup.find_all('article', class_='product_pod')

    for book in books:
        title = book.h3.a['title']

        price_text = book.find('p', class_='price_color').text
        price = float(price_text.replace('£', ''))

        stock = book.find('p', class_='instock availability').text.strip()

        print(f'Titulo: {title}')
        print(f'Precio: {price}')
        print(f'Disponibilidad: {stock}')

        book_info = {
            'title': title,
            'price': price,
            'availability': stock
        }

        all_books_data.append(book_info)

df = pd.DataFrame(all_books_data)
df.to_csv('books.csv', index=False)