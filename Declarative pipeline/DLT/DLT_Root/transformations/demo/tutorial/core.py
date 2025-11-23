# import dlt

# @dlt.table(
#     name="first_stream_table"
# )
# def first_stream_table():
#     df = spark.readStream.table("dlt_asha.source.orders")
#     return df

# @dlt.materialized_view(
#     name="first_mat_view"
# )
# def first_mat_view():
#     df = spark.read.table("dlt_asha.source.orders")
#     return df
# # The code indentation is now consistent and correct.

# @dlt.view(
#     name="first_batch_view"
# )
# def first_batch_view():
#     df = spark.read.table("dlt_asha.source.orders")
#     return df
# # The code indentation is now consistent and correct.



# @dlt.view(
#     name="first_streaming_view"
# )
# def first_streaming_view():
#     df = spark.readStream.table("dlt_asha.source.orders")
#     return df
# # The code indentation is now consistent and correct.

