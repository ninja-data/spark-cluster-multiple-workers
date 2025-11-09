from pyspark.sql import SparkSession

# Create Spark session
spark = (
    SparkSession.builder
    .appName("MyPySparkJob")
    .master("spark://spark-master:7077")
    .getOrCreate()
)

# Create simple DataFrame
data = [("Alice", 34), ("Bob", 25), ("Charlie", 50)]
columns = ["name", "age"]
df = spark.createDataFrame(data, columns)
df.cache()
df.count()


# ACTION 1: Show the DataFrame
df.show()

# ACTION 2: Save result to shared folder (inside container)
df.write.mode("overwrite").csv("/opt/spark/apps/output/people")

# Stop the Spark session
spark.stop()
