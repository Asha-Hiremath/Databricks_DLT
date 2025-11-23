import dlt

#sales_expecation
sales_expectation = {
    "rule 1": "sales_id IS NOT NULL"    
}           

# Create the target table for streaming ingestion
dlt.create_streaming_table(
    name="sales_stg",
    expect_all_or_drop=sales_expectation
    )

# Create east sales flow
@dlt.append_flow(target="sales_stg")
def east_sales():
    df = spark.readStream.table("dlt_asha.source.sales_east")
    return df

# Create west sales flow
@dlt.append_flow(target="sales_stg")
def west_sales():
    df = spark.readStream.table("dlt_asha.source.sales_west")
    return df
