import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import requests
from bs4 import BeautifulSoup

# 1.---Load and explore dataset---
df = pd.read_csv("salestask80.csv")

print("First 5 Records:\n", df.head())
print("\nDescriptive Statistics:\n", df.describe())

sorted_df = df.sort_values(by="Sales", ascending=False)
print("\nTop 5 Sales Records:\n", sorted_df.head(5))

region_analysis = df.groupby("Region").agg(Total_Sales=("Sales", "sum"),Average_Profit=("Profit", "mean"))
print("\nRegion-wise Analysis:\n", region_analysis)

print("\nCorrelation between Sales and Profit:")
print(df["Sales"].corr(df["Profit"]))

# 2.---Visualizations using Matplotlib---
# line chart- monthly sales
plt.figure()
plt.plot(df["Month"], df["Sales"], marker="o")
plt.title("Monthly sales performance")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.savefig("line_chart.png")
plt.close()

# Bar chart- region-wise total sales
plt.figure()
region_analysis["Total_Sales"].plot(kind="bar")
plt.title("Region-wise total sales")
plt.xlabel("Region")
plt.ylabel("Total Sales")
plt.savefig("bar_chart.png")
plt.close()

# Scatter plot - Sales vs profit
plt.figure()
plt.scatter(df["Sales"], df["Profit"])
plt.title("Sales vs profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.savefig("scatter_plot.png")
plt.close()

# Histogram - profit distribution
plt.figure()
plt.hist(df["Profit"], bins=5)
plt.title("Profit distribution")
plt.xlabel("Profit")
plt.ylabel("Frequency")
plt.savefig("histogram.png")
plt.close()

# Box plot - Sales distribution
plt.figure()
plt.boxplot(df["Sales"])
plt.title("Sales Box plot")
plt.ylabel("Sales")
plt.savefig("box_plot.png")
plt.close()

print("\nCharts saved successfully")

# 3.---Correlation Heatmap using Seaborn---
corr_matrix = df.corr(numeric_only=True)
print("\nCorrelation Matrix:\n", corr_matrix)

plt.figure(figsize=(6,4))
sns.heatmap(corr_matrix, annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("heatmap.png")
plt.close()

print("Strongest relationship is between Sales and profit")

# 4.---Web Scraping---
print("\nWeb Scraping Products:")

url = "https://books.toscrape.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

products = soup.find_all("article", class_="product_pod")[:5]

for product in products:
    name = product.h3.a["title"]
    price = product.find("p", class_="price_color").text
    rating = product.find("p", class_="star-rating")["class"][1]
    print(f"Product: {name} | Price: {price} | Rating: {rating}")


# 5.--- big data processing using PySpark---
from pyspark.sql import SparkSession
from pyspark.sql.functions import sum as spark_sum, avg

spark = SparkSession.builder.appName("SalesAnalytics").getOrCreate()

spark_df = spark.read.csv("salestask80.csv", header=True, inferSchema=True)

print("\nPySpark Schema:")
spark_df.printSchema()

print("\nPySpark Sample Records:")
spark_df.show(5)

print("\nSales above 30000:")
spark_df.filter(spark_df.Sales > 30000).show()

print("\nRegion-wise Aggregation:")
spark_df.groupBy("Region").agg(spark_sum("Sales").alias("Total_Sales"),avg("Profit").alias("Average_Profit")).show()
spark.stop()



