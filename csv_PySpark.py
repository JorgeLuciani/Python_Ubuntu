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

df.printSchema()
df.show()

#df_filtrado = df.filter(df["MESVENCI"] == "03/2026")
#df_filtrado.show()
