import requests
from bs4 import BeautifulSoup
import pandas as pd

headers = {
    "User-Agent" : "ws_practice/1.0"
}
page = requests.get("https://en.wikipedia.org/wiki/List_of_largest_companies_in_the_United_States_by_revenue", headers = headers, timeout = 10)
soup = BeautifulSoup(page.text, "lxml")
table = soup.find_all("table")[0]
world_titles = table.find_all("th")
world_table_titles = [title.text for title in world_titles]#columns

df = pd.DataFrame(columns = world_table_titles)


column_data = table.find_all("tr")
for row in column_data[1:]:
    row_data = row.find_all("td")
    individual_row_data = [data.text.strip() for data in row_data]
    length = len(df)
    df.loc[length] = individual_row_data

df.to_excel(r"C:\Users\USER\Desktop\webscrapingproject.xlsx")

