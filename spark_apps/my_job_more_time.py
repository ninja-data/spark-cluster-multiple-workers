from pyspark.sql import SparkSession
from pyspark import StorageLevel
import time

spark = (
    SparkSession.builder
    .appName("MyPySparkJob")
    .master("spark://spark-master:7077")
    .config("spark.driver.host", "localhost")
    .config("spark.driver.port", "4040")
    .getOrCreate()
)


data = [(i, i*2) for i in range(5_000_000)]
df = spark.createDataFrame(data, ["x", "y"])

df.persist(StorageLevel.MEMORY_AND_DISK)
print("Count:", df.count())

# keep job alive to inspect the UI
print("Sleeping for 300 seconds... open the Spark UI at http://localhost:9090")
time.sleep(300)

spark.stop()
