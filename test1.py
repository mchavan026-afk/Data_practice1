from pyspark.sql import SparkSession
spark=SparkSession.builder.appName("m").getOrCreate()
sc=spark.sparkContext
rdd=sc.parallelize([1,2,3,4])
print(rdd.collect())