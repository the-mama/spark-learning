
It includes realistic scenarios for:
Data cleaning: nulls, whitespace, inconsistent casing
Deduplication: duplicate records included intentionally
Transformations: dates, timestamps, calculations, conditional logic
Aggregations: sales, customers, products, regions
Joins: customer/product-style relationships
Window functions: ranking, running totals, latest orders
Date operations: order/delivery dates and intervals
JSON: customer_metadata_json
Arrays/string manipulation: product_tags
Data quality: missing values and inconsistent data
Incremental processing: batch_id, ingestion_timestamp
Business analysis: revenue, discount, tax, orders, returns
Partitioning: suitable order_date / country columns
Spark SQL: all fields can be queried directly after creating a DataFrame
Good practice progression
Read CSV with explicit schema
Inspect schema and data quality
Clean nulls and whitespace
Remove duplicates
Parse timestamps
Create calculated columns
groupBy aggregations
Window functions
JSON extraction
String/array transformations
Joins
Incremental load logic
Write to Parquet
Write to Delta
Partition the data
Build a small Bronze → Silver → Gold pipeline
If you want to master Spark, this dataset is a good starting point because it deliberately contains some messy data rather than being a perfectly clean CSV.