from pyspark.sql import SparkSession
from pyspark.sql.types import *
from pyspark.sql.functions import *

spark = SparkSession.builder \
    .appName("TransactionStreaming") \
    .getOrCreate()

spark.sparkContext.setLogLevel("WARN")

schema = StructType([
    StructField("transaction_id", IntegerType()),
    StructField("timestamp", StringType()),
    StructField("product", StringType()),
    StructField("city", StringType()),
    StructField("quantity", IntegerType()),
    StructField("price", IntegerType())
])

input_path = "stream_data"
output_path = "data/serving/stream"

df = spark.readStream \
    .schema(schema) \
    .json(input_path)

df = df.withColumn(
    "revenue",
    col("quantity") * col("price")
)

query = df.writeStream \
    .format("parquet") \
    .outputMode("append") \
    .option("path", output_path) \
    .option("checkpointLocation", "logs/checkpoint") \
    .start()

query.awaitTermination()