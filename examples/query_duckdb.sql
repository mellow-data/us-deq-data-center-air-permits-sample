-- Inspect US State DEQ Data Center & Title V Air Permits Sample Dataset sample locally with DuckDB
DESCRIBE SELECT * FROM 'data/sample.parquet';
SELECT * FROM 'data/sample.parquet' LIMIT 15;
