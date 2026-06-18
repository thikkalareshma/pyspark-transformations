from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("Demo").getOrCreate()

data = [
    ("John", "IT", 50000),
    ("Sara", "HR", 45000),
    ("Mike", "IT", 60000)
]

df = spark.createDataFrame(
    data,
    ["name", "department", "salary"]
)

df.show()

df.groupBy("department").avg("salary").show()
