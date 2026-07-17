import os

import pandas as pd
import matplotlib.pyplot as plt

from mysql_helper import MySqlHelper


plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]
plt.rcParams["axes.unicode_minus"] = False


class DoubanVisualizer:
    def __init__(self):
        self.db = MySqlHelper(
            host="localhost",
            port=3306,
            user="root",
            password="miku3901",
            database="douban_db"
        )

        self.output_dir = r"D:\Online Intern\Douban_spider\charts"

        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)

    def load_data(self):
        """
        从 MySQL 读取豆瓣电影数据
        """
        sql = """
        SELECT
            movie_rank,
            title,
            rating,
            vote_count,
            quote,
            movie_year,
            country,
            genres,
            director,
            detail_url
        FROM douban_top_movies
        ORDER BY movie_rank;
        """

        data = self.db.fetch_all(sql)
        df = pd.DataFrame(data)

        return df

    def plot_rating_top10(self, df):
        """
        绘制评分最高 Top10 电影
        """
        top10 = df.sort_values(
            by=["rating", "vote_count"],
            ascending=[False, False]
        ).head(10)

        top10 = top10.sort_values(by="rating", ascending=True)

        plt.figure(figsize=(10, 6))
        plt.barh(top10["title"], top10["rating"])

        plt.xlabel("Rating")
        plt.ylabel("Movie")
        plt.title("Top 10 Movies by Rating in Douban Top100")

        plt.xlim(9.0, 10.0)
        plt.tight_layout()

        output_path = os.path.join(self.output_dir, "rating_top10.png")
        plt.savefig(output_path, dpi=300)
        plt.close()

        print(f"已生成图表: {output_path}")

    def plot_year_distribution(self, df):
        """
        绘制各年代电影数量分布
        """
        df = df.copy()
        df["decade"] = (df["movie_year"] // 10 * 10).astype(int).astype(str) + "s"

        decade_counts = df["decade"].value_counts().sort_index()

        plt.figure(figsize=(10, 6))
        plt.bar(decade_counts.index, decade_counts.values)

        plt.xlabel("Decade")
        plt.ylabel("Number of Movies")
        plt.title("Movie Count by Decade in Douban Top100")

        plt.tight_layout()

        output_path = os.path.join(self.output_dir, "year_distribution.png")
        plt.savefig(output_path, dpi=300)
        plt.close()

        print(f"已生成图表: {output_path}")

    def plot_country_distribution(self, df):
        """
        绘制国家/地区电影数量分布
        """
        country_counts = df["country"].value_counts().head(10)
        country_counts = country_counts.sort_values(ascending=True)

        plt.figure(figsize=(10, 6))
        plt.barh(country_counts.index, country_counts.values)

        plt.xlabel("Number of Movies")
        plt.ylabel("Country / Region")
        plt.title("Top 10 Countries / Regions in Douban Top100")

        plt.tight_layout()

        output_path = os.path.join(self.output_dir, "country_distribution.png")
        plt.savefig(output_path, dpi=300)
        plt.close()

        print(f"已生成图表: {output_path}")

    def plot_rating_vote_scatter(self, df):
        """
        绘制评分与评价人数关系散点图
        """
        plt.figure(figsize=(10, 6))
        plt.scatter(df["vote_count"], df["rating"], alpha=0.7)

        plt.xlabel("Vote Count")
        plt.ylabel("Rating")
        plt.title("Rating vs Vote Count in Douban Top100")

        plt.tight_layout()

        output_path = os.path.join(self.output_dir, "rating_vote_scatter.png")
        plt.savefig(output_path, dpi=300)
        plt.close()

        print(f"已生成图表: {output_path}")

    def plot_genre_distribution(self, df):
        """
        绘制电影类型分布
        """
        genre_list = []

        for genres in df["genres"].dropna():
            for genre in genres.split():
                genre_list.append(genre)

        genre_counts = pd.Series(genre_list).value_counts().head(10)
        genre_counts = genre_counts.sort_values(ascending=True)

        plt.figure(figsize=(10, 6))
        plt.barh(genre_counts.index, genre_counts.values)

        plt.xlabel("Frequency")
        plt.ylabel("Genre")
        plt.title("Top 10 Genres in Douban Top100")

        plt.tight_layout()

        output_path = os.path.join(self.output_dir, "genre_distribution.png")
        plt.savefig(output_path, dpi=300)
        plt.close()

        print(f"已生成图表: {output_path}")

    def plot_director_top10(self, df):
        """
        绘制导演上榜数量 Top10
        """
        director_counts = df["director"].value_counts().head(10)
        director_counts = director_counts.sort_values(ascending=True)

        plt.figure(figsize=(10, 6))
        plt.barh(director_counts.index, director_counts.values)

        plt.xlabel("Number of Movies")
        plt.ylabel("Director")
        plt.title("Top 10 Directors by Movie Count in Douban Top100")

        plt.tight_layout()

        output_path = os.path.join(self.output_dir, "director_top10.png")
        plt.savefig(output_path, dpi=300)
        plt.close()

        print(f"已生成图表: {output_path}")

    def run(self):
        """
        运行可视化流程
        """
        df = self.load_data()

        print(f"成功读取 {len(df)} 条电影数据")
        print(df.head())

        self.plot_rating_top10(df)
        self.plot_year_distribution(df)
        self.plot_country_distribution(df)
        self.plot_rating_vote_scatter(df)
        self.plot_genre_distribution(df)
        self.plot_director_top10(df)

        self.db.close()


if __name__ == "__main__":
    visualizer = DoubanVisualizer()
    visualizer.run()