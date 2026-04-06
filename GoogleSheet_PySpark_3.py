# Necessário: pip install gspread pandas
import pandas as pd

from pyspark.sql import SparkSession

# Iniciar Spark
spark = SparkSession.builder.appName("GoogleSheetsToSpark").getOrCreate()

url = "https://docs.google.com/spreadsheets/d/14mwg9qyWVCvDhzRyp6kIbGs_G8pF8-y5MnI3fulBjxY/edit?usp=sharing"

data = pd.read_csv(url)

df = spark.createDataFrame(data)

df.show()
