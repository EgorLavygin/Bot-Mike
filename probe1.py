import requests
from bs4 import BeautifulSoup
import csv


URL = 'https://jptrade.ru/chinacar/info/popular-auto-do-160/'
HEADERS = {'user_agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Mobile Safari/537.36',
           'accept': '*/*'}
HOST = 'https://jptrade.ru'
FILE = 'cars.csv'


def get_html(url, params=None):
    r = requests.get(url, headers=HEADERS, params=params)
    return r

def get_content(html):
    soup = BeautifulSoup(html, 'html.parser')
    items = soup.find_all('div', class_= 'stats_list_item')

    cars = []
    for item in items:
        cars.append({
            'title': item.find('div', class_='item_name').get_text(strip=True),
            'link': HOST + item.find('a', class_='linkItem').get('href'),
            'price': item.select_one('div.item_td2 p:nth-of-type(6)').get_text(). replace('Цена: ', '')
        })
    return cars


def save_file(items, path):
    with open(path, 'w', newline='') as file:
        writer = csv.writer(file, delimiter=';')
        writer.writerow(['Марка', 'Ссылка', 'Цена'])
        for item in items:
            writer.writerow([item['title'], item['link'], item['price']])


def parse():
    html = get_html(URL)
    if html.status_code == 200:
        cars = get_content(html.text)
        print(f'Получено {len(cars)} автомобилей')
        save_file(cars, FILE)
    else:
        print('Error')

parse()