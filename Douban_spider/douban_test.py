import re
import requests
from bs4 import BeautifulSoup


url = "https://movie.douban.com/top250"

headers = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0.0.0 Safari/537.36"
    ),
    "Accept": (
        "text/html,application/xhtml+xml,application/xml;"
        "q=0.9,image/avif,image/webp,*/*;q=0.8"
    ),
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
    "Connection": "keep-alive",
}


response = requests.get(url, headers=headers, timeout=10)
response.raise_for_status()
response.encoding = "utf-8"

soup = BeautifulSoup(response.text, "html.parser")

movie_items = soup.select("div.item")

print("第一页电影数量:", len(movie_items))

for item in movie_items[:5]:
    rank = item.select_one("em").get_text(strip=True)

    title = item.select_one("span.title").get_text(strip=True)

    rating = item.select_one("span.rating_num").get_text(strip=True)

    vote_count = 0
    all_spans = item.select("span")

    for span in all_spans:
        text = span.get_text(strip=True)
        if "人评价" in text:
            vote_count = int(text.replace("人评价", ""))
            break

    quote_tag = item.select_one("p.quote span")
    quote = quote_tag.get_text(strip=True) if quote_tag else ""

    detail_url = item.select_one("div.hd a").get("href")

    info_p = item.select_one("div.bd p")
    info_text = info_p.get_text(" ", strip=True) if info_p else ""

    director = ""
    year = None
    country = ""
    genres = ""

    director_match = re.search(r"导演:\s*(.*?)\s+主演:", info_text)
    if director_match:
        director = director_match.group(1).strip()
    else:
        director_match = re.search(r"导演:\s*(.*?)\s+\d{4}", info_text)
        if director_match:
            director = director_match.group(1).strip()

    year_match = re.search(r"(\d{4})", info_text)
    if year_match:
        year = int(year_match.group(1))

    parts = [part.strip() for part in info_text.split("/")]

    if len(parts) >= 3:
        country = parts[-2]
        genres = parts[-1]

    movie = {
        "movie_rank": int(rank),
        "title": title,
        "rating": float(rating),
        "vote_count": vote_count,
        "quote": quote,
        "year": year,
        "country": country,
        "genres": genres,
        "director": director,
        "detail_url": detail_url
    }

    print(movie)