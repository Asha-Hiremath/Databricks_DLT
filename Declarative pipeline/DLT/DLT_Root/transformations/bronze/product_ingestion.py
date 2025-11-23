import dlt
from pyspark.sql.functions import *

product_rules = {
    "rule_1": "product_id IS NOT NULL",
    "rule_2": "price >= 0"
}

@dlt.table(
    name="product_stg",
    comment="Staged product data with basic quality checks"
)
@dlt.expect_all_or_drop(product_rules)
def product_stg():
    return (
        spark.readStream
            .table("source.products")
    )


