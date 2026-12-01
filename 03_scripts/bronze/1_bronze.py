from pyspark import pipelines as dp
from pyspark.sql import functions as F

dataset_path = spark.conf.get("dataset_path")

@dp.table (
name= "ordes_raw", comment = "The raw books orders, ingested from orders-raw" )
def process_orders():
    orders_df = (spark.readStream.format("cloudFiles")
        .option("cloudFiles.format", "json")
        .option("cloudFiles.inferColumnTypes", "true")
        .option("cloudFiles.schemaLocation", f"{dataset_path}/orders-json-raw")
        .load(f"{dataset_path}/orders-json-raw"))
    return orders_df


dp.materialized_view()
def cutomers():
    customers_df = spark.table(f"{dataset_path}/customers-json") 
    return customers_df
