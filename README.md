# NCAA FBS Football Standings ETL Pipeline

## Project Overview

This Python-based ETL (Extract, Transform, Load) pipeline is designed to collect real-time NCAA FBS standings and statistics from a public API, process the raw JSON data, and transform it into a clean, normalized CSV format. This processed data serves as the foundation for downstream applications, most notably the [fbs-standings-springboot-application]([link-to-your-fbs-standings-springboot-repo](https://github.com/notwilliam1/fbs-standings-springboot-application)) – a backend service that exposes these standings via a RESTful API.

The pipeline ensures that the consuming application always has access to up-to-date and consistently formatted football data.

## Features

* **Automated Data Extraction:** Fetches current FBS football standings from `https://ncaa-api.henrygd.me`.
* **Robust Error Handling:** Implements `try-except` blocks to gracefully manage network issues and API response errors.
* **JSON to CSV Transformation:** Parses nested JSON structures and flattens them into a tabular CSV format suitable for database ingestion or further analysis.
* **Data Normalization:** Enriches team data by explicitly adding `conference` information to each team's record.
* **Dynamic Output Management:** Automatically creates an `output` directory and stores the generated CSV file.

## Stack

* **Python 3.14.2:** 
* **`requests`**
* **`csv`** 
* **`json`** 
* **`os`** 

## How it Works

1.  **Extract (`fetch_data`):**
    * Makes an HTTP GET request to the specified NCAA API endpoint.
    * Handles potential network errors or invalid HTTP responses.
    * Returns the raw data as a JSON object.

2.  **Transform (`json_to_csv`):**
    * Receives the raw JSON data.
    * Iterates through conferences and their respective standings.
    * Injects the `conference` name into each team's dictionary.
    * Dynamically determines CSV headers from the first team's data.
    * Writes the flattened team data into a `fbs_standings.csv` file within the `output/` directory.
    * Includes basic data validation to ensure correct JSON structure.

3.  **Load (Implicit):**
    * The generated `fbs_standings.csv` file is then loaded into a PostgreSQL database (e.g., using `COPY` command or a custom script) which is consumed by the Java Spring Boot backend for serving the football standings.

## Getting Started

### Prerequisites

* Python 3.6+ installed on your system.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/notwilliam1/fbs-data-pipeline](https://github.com/notwilliam1/fbs-data-pipeline)
    cd fbs-data-pipeline
    ```

2.  **Set up a Virtual Environment (Optional but recommended):**
    ```bash
    python -m venv venv
    # On Windows:
    venv\Scripts\activate
    # On macOS/Linux:
    source venv/bin/activate
    ```

3.  **Install dependencies via requirements.txt:**
    Using the `requirements.txt` ensures your environment matches the development environment:
    ```bash
    pip install -r requirements.txt
    ```

### Usage

To execute the pipeline and generate the data output:

```bash
python main.py
