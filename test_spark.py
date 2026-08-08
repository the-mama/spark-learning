from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("MyFirstSparkApp") \
    .master("local[*]") \
    .getOrCreate()

df = spark.range(3)
print("Hello, Spark!")
df.show()

spark.stop()