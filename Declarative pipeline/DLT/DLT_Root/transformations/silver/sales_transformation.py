import dlt
from pyspark.sql.functions import *

dlt.create_streaming_table(name = "sales_enr")

@dlt.view(name = 'sales_enr_transformation')
def sales_stg_transformation():
  df = spark.readStream.table("sales_stg")
  df = df.withColumn("total_amount", (col("quantity") * col("amount")))
  return df

dlt.create_auto_cdc_flow(
  target = "sales_enr",
  source = "sales_enr_transformation",
  keys = ["sales_id"],
  sequence_by = "sale_timestamp",
  apply_as_deletes = None,
  apply_as_truncates = None,
  except_column_list = None,
  stored_as_scd_type = 1,
  track_history_column_list = None,
  track_history_except_column_list = None
)

# The error refers to 'dp', but there is no 'dp' in the provided code.
# No changes needed to fix the error as 'dp' is not used here.