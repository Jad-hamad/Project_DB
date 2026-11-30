from pyspark import pipelines as dp
from pyspark.sql import functions as F

@dp.table
@dp.expect_or_drop("positive_quantity","quantity > 0")
@dp.expect_or_fail("valid_customer","f_name is not null and l_name is not null")
@dp.expect("recent_order","order_timestamp > '2020-01-01'")
def orders_cleaned():
  orders_df = spark.readStream.table("ordes_raw")
  customers_df = spark.table("customers")
  return (orders_df.join(customers_df, "customer_id","left")
                    .withColumn("order_timestamp",F.to_timestamp(F.col("order_timestamp")))
                    .withColumn("f_name",F.expr("profile:first_name"))
                    .withColumn("l_name",F.expr("profile:last_name"))
                    .withColumn("country",F.expr("profile:address:country"))
                    .select("order_id","quantity","customer_id","order_timestamp","f_name","l_name","books","country")
  )
