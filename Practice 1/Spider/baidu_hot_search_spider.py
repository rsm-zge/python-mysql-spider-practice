import requests
from bs4 import BeautifulSoup
from datetime import datetime
from mysql_helper import MySqlHelper

class BaiduHotSearchSpider:
    def __init__(self):
        self.url = "https://top.baidu.com/board?tab=realtime"
        self.headers = {
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/120.0.0.0 Safari/537.36"
            )
        }

        self.mysql_helper = MySqlHelper(
            password="miku3901",
            database="spider_db"
        )

    def fetch_page(self):
        response = requests.get(self.url, headers=self.headers, timeout=10)
        response.raise_for_status()
        
        html = response.text

        with open("baidu_hot_search.html", "w", encoding="utf-8") as file:
            file.write(html)

        return html
    
    def parse_data(self, html):
        soup = BeautifulSoup(html, "html.parser")

        hot_list = []

        cards = soup.select(".category-wrap_iQLoo")

        print("找到的热搜卡片数量：", len(cards))

        for index, card in enumerate(cards[:10], start=1):
            title_tag = card.select_one(".c-single-text-ellipsis")
            hot_score_tag = card.select_one(".hot-index_1Bl1a")

            if title_tag is None:
                continue

            keyword = title_tag.get_text(strip=True)

            if hot_score_tag is not None:
                hot_score = hot_score_tag.get_text(strip=True)
            else:
                hot_score = None

            item = {
                "rank_no": index,
                "keyword": keyword,
                "hot_score": hot_score,
                "source": "Baidu",
                "crawl_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            hot_list.append(item)

        return hot_list

    def save_to_mysql(self, hot_list):
        sql = """
            INSERT INTO baidu_hot_search
            (rank_no, keyword, hot_score, source, crawl_time)
            VALUES (%s, %s, %s, %s, %s)
        """

        for item in hot_list:
            params = (
                item["rank_no"],
                item["keyword"],
                int(item["hot_score"]) if item["hot_score"] else None,
                item["source"],
                item["crawl_time"]
            )
            self.mysql_helper.execute(sql, params)
            print("插入成功：", params)

    def run(self):
        html = self.fetch_page()
        hot_list = self.parse_data(html)

        print("爬取结果：")
        for item in hot_list:
            print(item)

        self.save_to_mysql(hot_list)


class Tester:
    def run(self):
        spider = BaiduHotSearchSpider()
        spider.run()


if __name__ == "__main__":
    tester = Tester()
    tester.run()