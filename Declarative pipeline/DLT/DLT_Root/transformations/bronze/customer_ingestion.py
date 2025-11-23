import dlt

# Customer data validation rules
customer_rules = {
    "rule 1": "customer_id IS NOT NULL",
    "rule 2": "customer_name IS NOT NULL"
}

@dlt.table(name="customers_stg")
@dlt.expect_all_or_drop(customer_rules)
def customer_stg():
    df = spark.readStream.table("dlt_asha.source.customrs")
    return df
