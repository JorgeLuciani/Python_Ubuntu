#Verificar se o PySpark esta instalado corretamente
from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("Test").getOrCreate()
print("PySpark instalado com sucesso!")

#Verificar se o PySpark esta instalado corretamente
from pyspark.sql import SparkSession

# Inicializar o SparkSession
spark = SparkSession.builder.appName("LerCSV").getOrCreate()

# Ler arquivo CSV
df = spark.read.format("csv") \
    .option("header", "true") \
    .option("inferSchema", "true") \
    .option("delimiter", ",") \
    .load("/media/sf_E_DRIVE/Jorge/OneDrive/Dados/SSIS/Dados/2026_04_02/dbContas/tbContas.csv")

# Exibir os dados
df.show()
df.printSchema()
