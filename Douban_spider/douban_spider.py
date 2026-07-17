import re
import time
import requests
from bs4 import BeautifulSoup


class DoubanSpider:
    def __init__(self):
        self.base_url = "https://movie.douban.com/top250"

        self.headers = {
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

    def fetch_html(self, start):
        """
        请求豆瓣 Top250 指定分页的 HTML
        start=0 表示第一页
        start=25 表示第二页
        start=50 表示第三页
        start=75 表示第四页
        """
        params = {
            "start": start
        }

        response = requests.get(
            self.base_url,
            headers=self.headers,
            params=params,
            timeout=10
        )

        response.raise_for_status()
        response.encoding = "utf-8"

        return response.text

    def parse_movie_item(self, item):
        """
        解析单个电影 item
        """
        rank = item.select_one("em").get_text(strip=True)

        title = item.select_one("span.title").get_text(strip=True)

        rating = item.select_one("span.rating_num").get_text(strip=True)

        vote_count = self.parse_vote_count(item)

        quote = self.parse_quote(item)

        detail_url = item.select_one("div.hd a").get("href")

        info_text = self.parse_info_text(item)

        director = self.parse_director(info_text)

        year = self.parse_year(info_text)

        country, genres = self.parse_country_and_genres(info_text)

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

        return movie

    def parse_vote_count(self, item):
        """
        解析评价人数
        """
        all_spans = item.select("span")

        for span in all_spans:
            text = span.get_text(strip=True)
            if "人评价" in text:
                return int(text.replace("人评价", ""))

        return 0

    def parse_quote(self, item):
        """
        解析电影短评
        """
        quote_tag = item.select_one("p.quote span")
        return quote_tag.get_text(strip=True) if quote_tag else ""

    def parse_info_text(self, item):
        """
        解析导演、主演、年份、国家、类型所在的文本区域
        """
        info_p = item.select_one("div.bd p")
        return info_p.get_text(" ", strip=True) if info_p else ""

    def parse_director(self, info_text):
        """
        从信息文本中解析导演
        """
        director_match = re.search(r"导演:\s*(.*?)\s+主演:", info_text)

        if director_match:
            return director_match.group(1).strip()

        director_match = re.search(r"导演:\s*(.*?)\s+\d{4}", info_text)

        if director_match:
            return director_match.group(1).strip()

        return ""

    def parse_year(self, info_text):
        """
        从信息文本中解析年份
        """
        year_match = re.search(r"(\d{4})", info_text)

        if year_match:
            return int(year_match.group(1))

        return None

    def parse_country_and_genres(self, info_text):
        """
        从信息文本中解析国家/地区和电影类型

        豆瓣列表页通常类似：
        导演: xxx 主演: xxx 1994 / 美国 / 犯罪 剧情
        """
        parts = [part.strip() for part in info_text.split("/")]

        if len(parts) >= 3:
            country = parts[-2]
            genres = parts[-1]
            return country, genres

        return "", ""

    def parse_list_page(self, html):
        """
        解析一页电影列表
        """
        soup = BeautifulSoup(html, "html.parser")
        movie_items = soup.select("div.item")

        movies = []

        for item in movie_items:
            movie = self.parse_movie_item(item)
            movies.append(movie)

        return movies

    def get_top100_movies(self):
        """
        爬取豆瓣电影 Top100
        """
        all_movies = []

        for start in [0, 25, 50, 75]:
            print(f"正在爬取 start={start} 的页面")

            html = self.fetch_html(start)
            movies = self.parse_list_page(html)

            print(f"本页解析到 {len(movies)} 部电影")

            all_movies.extend(movies)

            time.sleep(1)

        return all_movies[:100]