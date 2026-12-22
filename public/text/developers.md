# Open Networking Datasets & Machine-Readable APIs

Canonical HTML: https://routeriphub.com/developers/

[Home](https://routeriphub.com/) › **Developer & Open Datasets**

Open Data Initiative • CC BY 4.0 & MIT License


Direct open-access database downloads for network administrators, developers, IT support engineers, and automated diagnostic tools. Verified router gateway IPs, default credentials, and CIDR subnet mappings.

Developer Quick Access

All RouterIPHub datasets are maintained under open licenses with zero paywalls. You can query endpoints directly over HTTP or download raw database dumps in JSON, CSV, or ANSI SQL format for local offline integration in network scanners, inventory software, and diagnostic scripts.

## Official GitHub Repository

 GITHUB

Fork, clone, or star the official open-source repository containing verified router default IPs, factory credentials, and CIDR subnet tables.

  [Open-Source Router Dataset (GitHub) →](https://github.com/routeriphub/default-router-ip-database)

## Complete JSON Dataset

 .JSON

Standard JSON array containing router model names, manufacturer names, default gateway IPs, local web portals, default usernames, passwords, and technical notes.

[Download JSON](https://routeriphub.com/data/routers.json)   [Inspect API](https://routeriphub.com/data/routers.json)

## Tabular CSV Dataset

 .CSV

RFC 4180 compliant comma-separated values file formatted for direct import into Microsoft Excel, Google Sheets, LibreOffice Calc, or pandas dataframes.

[Download CSV](https://routeriphub.com/data/routers.csv)   [View Raw](https://routeriphub.com/data/routers.csv)

## SQL Schema & Dump

 .SQL

Full database table creation schema (`CREATE TABLE router_credentials`) with batched INSERT statements compatible with PostgreSQL, MySQL, SQLite, and MariaDB.

[Download SQL](https://routeriphub.com/data/routers.sql)   [View SQL](https://routeriphub.com/data/routers.sql)

## Gateway Subnets JSON

 .JSON

Complete CIDR subnet specifications for major gateways (192.168.1.1, 192.168.0.1, 10.0.0.1) including network ID, broadcast IP, wildcard masks, and usable host counts.

[Download Subnets](https://routeriphub.com/data/gateways.json)   [View JSON](https://routeriphub.com/data/gateways.json)

## Quick Integration Snippets

Incorporate RouterIPHub's live datasets directly into your network engineering scripts:

Python 3 (Fetch & Filter by Brand)

```
import json
import urllib.request

url = "https://routeriphub.com/data/routers.json"
with urllib.request.urlopen(url, timeout=15) as response:
    routers = json.load(response)

for router in routers:
    if router.get("brand", "").lower() == "asus":
        print(router["brand"], router["model_name"], router["hardware_type"], sep=" | ")
```

cURL / JQ Terminal Pipe

```
curl -fsSL https://routeriphub.com/data/routers.json | jq -e '
  .[] | select((.brand // "" | ascii_downcase) == "asus")
  | {brand, model_name, hardware_type}
'
```

## Machine-Readable AI Context Files (llms.txt)

RouterIPHub implements the standardized `/llms.txt` and `/llms-full.txt` specifications, providing plain-text markdown datasets optimized for retrieval-augmented generation (RAG), LLM embeddings, and autonomous agent queries:

[View llms.txt (Standard) →](https://routeriphub.com/llms.txt)   [View llms-full.txt (Full Dataset) →](https://routeriphub.com/llms-full.txt)

### Related Diagnostic Guides & Resources

Looking for additional configuration support? Explore our verified [Router Models Directory (252 Models)](https://routeriphub.com/routers/), [192.168.1.1 Gateway Setup](https://routeriphub.com/ip/192-168-1-1/), [192.168.0.1 Gateway Setup](https://routeriphub.com/ip/192-168-0-1/), [10.0.0.1 Admin Login](https://routeriphub.com/ip/10-0-0-1/).
