import dlt
from pyspark.sql.functions import col

dlt.create_streaming_table(name = "product_enr")

@dlt.view(name = 'product_enr_transformation')
def sales_stg_transformation():
  df = spark.readStream.table("product_stg")
  df = df.withColumn("price", col("price").cast("integer"))
  return df

dlt.create_auto_cdc_flow(
  target = "product_enr",
  source = "product_enr_transformation",
  keys = ["product_id"],
  sequence_by = "last_updated",
  apply_as_deletes = None,
  apply_as_truncates = None,
  except_column_list = None,
  stored_as_scd_type = 1,
  track_history_column_list = None,
  track_history_except_column_list = None
)

# The error refers to 'dp', but there is no 'dp' in the provided code.
# No changes needed to fix the error as 'dp' is not used here.