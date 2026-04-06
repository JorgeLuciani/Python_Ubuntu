# Necessário: pip install gspread pandas
import gspread
from pyspark.sql import SparkSession

# Autenticação
gc = gspread.service_account(filename='caminho/para/seu-chave.json')

# Abrir a planilha
sh = gc.open_by_key('SUA_ID_DA_PLANILHA_AQUI')
worksheet = sh.sheet1 # Primeira página

# Obter todos os valores
data = worksheet.get_all_records() # Retorna uma lista de dicionários

# Converter para Spark
spark = SparkSession.builder.appName("GoogleSheets").getOrCreate()
df = spark.createDataFrame(data)

df.show()
