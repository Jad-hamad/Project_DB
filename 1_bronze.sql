-- Please edit the sample below

CREATE OR REFRESH STREAMING TABLE orders_raw
 Comment "The raw books orders, ingested from oreders-raw"
AS SELECT
    *
FROM STREAM READ_FILES(
    "${dataset_path}/orders-json-raw/",
    format => "json",
    inferColumnTypes => true
);

Create or refresh materialized view customers comment "The customers lookup table, ingested from customers-json" as select * from read_files("${dataset_path}/customers-json/", format => "json", inferColumnTypes => true);
