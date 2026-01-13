# CoinGecko ETL Pipeline

This project implements a **production-style ETL pipeline** that ingests cryptocurrency market data from the **CoinGecko API**, stores raw data for traceability, transforms it into a clean analytical format, and loads it into **PostgreSQL using incremental UPSERTs**.

The pipeline is **idempotent**, meaning it can be executed multiple times without creating duplicate records.

---

## Project Overview

The pipeline performs the following steps:

1. **Extract**  
   Fetches real-time cryptocurrency market data (Bitcoin, Ethereum, Solana) from the CoinGecko API.

2. **Raw Data Storage**  
   Saves the raw JSON response with a UTC timestamp to allow auditing and reprocessing.

3. **Transform**  
   Cleans, normalizes, and enforces a consistent schema using Pandas.

4. **Load (UPSERT)**  
   Loads data into PostgreSQL using a composite primary key to prevent duplicates.

5. **Repeatable Execution**  
   The pipeline can be safely executed multiple times.



