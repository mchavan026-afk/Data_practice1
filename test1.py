from pyspark.sql import SparkSession
spark=SparkSession.builder.appName("m").getOrCreate()
sc=spark.sparkContext
rdd=sc.parallelize([1,2,3,4])
rdd1=rdd.map(lambda x : x *2)
print(rdd1.collect())