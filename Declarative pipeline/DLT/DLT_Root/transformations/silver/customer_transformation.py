import dlt
from pyspark.sql.functions import col, upper

dlt.create_streaming_table(name = "customer_enr")

@dlt.view(name = 'customer_enr_transformation')
def sales_stg_transformation():
  df = spark.readStream.table("dlt_asha.dltschema.customers_stg")
  df = df.withColumn("customer_name", upper(col("customer_name")))
  return df

dlt.create_auto_cdc_flow(
  target = "customer_enr",
  source = "customer_enr_transformation",
  keys = ["customer_id"],
  sequence_by = "last_updated",
  apply_as_deletes = None,
  apply_as_truncates = None,
  except_column_list = None,
  stored_as_scd_type = 1,
  track_history_column_list = None,
  track_history_except_column_list = None
)