# Bookstore Data Engineering Project

A data engineering project implementing the Medallion Architecture (Bronze, Silver, and Gold layers) using Apache Spark and PySpark to manage and transform customer and order data for a bookstore. The project leverages **streaming tables** for incremental data ingestion and **materialized views** for efficient data transformations and analytical queries.

## 🏗️ Architecture

The project follows the Medallion Architecture, consisting of three layers:
- **Bronze:** Ingests and stores raw customer and order data.
- **Silver:** Cleans, validates, and transforms the data.
- **Gold:** Produces curated datasets for analytics and reporting.

## 🛠️ Technologies
- Databricks
- Apache Spark
- PySpark
- Spark SQL
- Delta Lake
- Unity Catalog

## 🛡️ License
[MIT](LICENSE). Use it, change it, share it, with attribution.
