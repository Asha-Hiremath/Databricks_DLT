# import dlt
# from pyspark.sql.functions import *

# @dlt.table(name="staging_orders")
# def staging_orders():
#     return spark.readStream.table("dlt_asha.source.orders")

# @dlt.view(name="staging_orders_view")
# def transformed_view():
#     df = spark.readStream.table("live.staging_orders")
#     df = df.withColumn("order_status", lower(col("order_status")))
#     return df

# @dlt.table(name="aggregated_orders")
# def aggregated_orders():
#     df = spark.readStream.table("live.staging_orders_view")
#     df = df.groupBy("order_status").count()
#     return df