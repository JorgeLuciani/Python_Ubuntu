#pip install gspread oauth2client pandas pyspark

import gspread
from oauth2client.service_account import ServiceAccountCredentials

from pyspark.sql import SparkSession

import pandas as pd

# Iniciar Spark
spark = SparkSession.builder.appName("GoogleSheetsToSpark").getOrCreate()

# Autenticação
scope = ['https://spreadsheets.google.com/feeds', 'https://www.googleapis.com/auth/drive']
creds = ServiceAccountCredentials.from_json_keyfile_name('seu-arquivo-credenciais.json', scope)
client = gspread.authorize(creds)

# Abrir a planilha
sheet = client.open("MeusPapeis").sheet1

# Ler dados e converter para Pandas
data = sheet.get_all_records()
pdf = pd.DataFrame(data)

# Converter para PySpark DataFrame
spark_df = spark.createDataFrame(pdf)
spark_df.show()

