<p align="center">
  <img src="https://mellowdata.net/logo.png" alt="Mellow Data logo" width="72" height="72">
</p>

# US State DEQ Data Center & Title V Air Permits Sample Dataset

Sample of permitted industrial and data-center emission units extracted from official US State DEQ Title V air permit PDFs with generator capacities plus fuel types and NOx/CO/VOC limits.

This repository contains a **75-row sample** (`data/sample.csv`, `data/sample.parquet`, `data/sample.jsonl`) from the live Mellow Data database (**3,721 records**; query `GET https://api.mellowdata.net/v1/health` for exact live counts).

**Direct REST API & Remote MCP (Mellow Data):** [https://mellowdata.net](https://mellowdata.net) (`https://api.mellowdata.net/v1/deq-permits` | `https://api.mellowdata.net/mcp`)

**Apify Store Actor:** [https://apify.com/mellowbot/us-state-deq-data-center-title-v-air-permits](https://apify.com/mellowbot/us-state-deq-data-center-title-v-air-permits) ($28 / 1,000 records)

## Common Use Cases

- Estimate hyperscale data center backup power capacity from permitted diesel generator MW/kW ratings
- Benchmark state Title V pollutant limits (NOx / CO / VOC / PM) across industrial equipment
- Monitor air permit expirations and new combustion turbine or boiler installations by county

## Schema (19 columns in sample)

`state`, `agency`, `facility_name`, `permit_number`, `county`, `city`, `record_type`, `permit_type`, `effective_date`, `expiration_date`, `unit_id`, `equipment_category`, `unit_description`, `capacity_value`, `capacity_unit`, `fuel_type`, `pollutant_limits_json`, `is_data_center`, `extraction_method`

See `schema/record.schema.json` (JSON Schema Draft-07) and `examples/models.py` for typed Python bindings.

## Sample Preview (first 5 rows)

| state | agency | facility_name | permit_number | county | city |
| --- | --- | --- | --- | --- | --- |
| MI | MI_EGLE | General Motors LLC - Milford Proving Ground | MI-ROP-A5262-2021 | OAKLAND | MILFORD |
| MI | MI_EGLE | General Motors LLC - Milford Proving Ground | MI-ROP-A5262-2021 | OAKLAND | MILFORD |
| MI | MI_EGLE | General Motors LLC - Milford Proving Ground | MI-ROP-A5262-2021 | OAKLAND | MILFORD |
| MI | MI_EGLE | General Motors LLC - Milford Proving Ground | MI-ROP-A5262-2021 | OAKLAND | MILFORD |
| MI | MI_EGLE | General Motors LLC - Milford Proving Ground | MI-ROP-A5262-2021 | OAKLAND | MILFORD |

## Query the Sample Locally with DuckDB

```sql
SELECT * FROM 'data/sample.parquet' LIMIT 10;
```

## Query the Full Live Dataset via Apify Standby HTTP or MCP

Connect any OAuth MCP client (Claude Desktop or ChatGPT) to `https://mcp.apify.com?tools=mellowbot/us-state-deq-data-center-title-v-air-permits` or call the immutable Actor Standby endpoint directly:

```bash
curl -X POST "https://7JyhdQZ2ZUys9wP7y.apify.actor/query" \
  -H "Authorization: Bearer $APIFY_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"equipmentCategory": "emergency_generator", "maxItems": 25}'
```

### Streamable HTTP MCP Tool Call (`query_us_deq_air_permits`)

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "tools/call",
  "params": {
    "name": "query_us_deq_air_permits",
    "arguments": {
  "equipmentCategory": "emergency_generator",
  "maxItems": 25
}
  }
}
```

## Included Code Artifacts & Automation Templates

- `server.json` (Official MCP Registry manifest using immutable Actor ID URL)
- `schema/record.schema.json` (JSON Schema Draft-07 record contract)
- `examples/models.py` (typed Python loader for CSV samples)
- `examples/load_pandas.py` (Pandas Parquet loader)
- `examples/clay_byok.json` (Clay HTTP API enrichment config under 200 KB)
- `workflows/n8n_mcp_workflow.json` (ready to import into n8n)
- `workflows/make_http_blueprint.json` (ready to import into Make.com)

## Access the Full Dataset

- Apify Store Actor & Interactive Input UI: https://apify.com/mellowbot/us-state-deq-data-center-title-v-air-permits
- Apify LLM Markdown Spec (for Clay Sculptor / agents): https://apify.com/mellowbot/us-state-deq-data-center-title-v-air-permits.md
- Apify MCP Server Registry: https://mcp.apify.com?tools=mellowbot/us-state-deq-data-center-title-v-air-permits
- Mellow Data Portal & Direct API Keys: https://mellowdata.net
- Direct Edge REST Endpoint: `https://api.mellowdata.net/v1/deq-permits` (health: `https://api.mellowdata.net/v1/health`)
- Direct Remote MCP Endpoint: `https://api.mellowdata.net/mcp`
- Support: `hello@mellowdata.net`
