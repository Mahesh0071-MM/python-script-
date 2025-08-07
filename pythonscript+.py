
import requests
from bs4 import BeautifulSoup
url="https://www.bbc.com/news"
headers={"users-agent":"mozilla/5.0"}
response=requests.get(url,headers=headers)
if response.status_code==200:
    soup = BeautifulSoup(response.text,"html.parser")
    page_title = soup.title.get_text(strip=True)
    h2_tags=soup.find_all("h2")
    extracted_headlines = []
    for h2 in h2_tags:
        text = h2.get_text(strip=True)
        if text:
            extracted_headlines.append(text)
        with open("a.txt", "w",encoding="utf-8")as f:
            f.write(f"page title:{page_title}\n\n")
            f.write("headlines:\n")
            for idx,headline in enumerate(extracted_headlines,start=1):
                f.write(f"{idx}. {headline} \n")
                print(f'{len(extracted_headlines)} headlines saved to a.txt')
    else:
        print("failed:{response.status_code}")
