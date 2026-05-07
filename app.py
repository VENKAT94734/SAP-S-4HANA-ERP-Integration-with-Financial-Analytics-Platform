from fastapi import FastAPI
from fastapi.responses import JSONResponse
import json
import random

app = FastAPI()

# -----------------------------------
# SAP ERP Sample Data
# -----------------------------------

sap_erp_data = {

    "company": "ABC Manufacturing Ltd",

    "financial_records": [

        {
            "invoice_id": "INV1001",
            "customer": "TCS",
            "amount": 250000,
            "currency": "INR"
        },

        {
            "invoice_id": "INV1002",
            "customer": "Infosys",
            "amount": 400000,
            "currency": "INR"
        },

        {
            "invoice_id": "INV1003",
            "customer": "Wipro",
            "amount": 150000,
            "currency": "INR"
        }

    ]
}

# -----------------------------------
# Root API
# -----------------------------------

@app.get("/")
def home():

    return {

        "message":
        "ERP API Integration Framework Running Successfully"

    }

# -----------------------------------
# Extract Data API
# -----------------------------------

@app.get("/extract")
def extract_data():

    return {

        "status": "Success",

        "source_system": "SAP S/4HANA",

        "data": sap_erp_data

    }

# -----------------------------------
# Transform Data API
# -----------------------------------

@app.get("/transform")
def transform_data():

    transformed = []

    for record in sap_erp_data["financial_records"]:

        transformed_record = {

            "invoice_number": record["invoice_id"],

            "client_name": record["customer"],

            "invoice_amount": record["amount"],

            "tax_amount": record["amount"] * 0.18,

            "analytics_score":
            random.randint(80, 100)

        }

        transformed.append(transformed_record)

    return {

        "status": "Success",

        "transformed_records": transformed

    }

# -----------------------------------
# Financial Analytics API
# -----------------------------------

@app.get("/analytics")
def analytics():

    total_revenue = 0

    for record in sap_erp_data["financial_records"]:

        total_revenue += record["amount"]

    return {

        "status": "Success",

        "total_invoices":
        len(sap_erp_data["financial_records"]),

        "total_revenue":
        total_revenue,

        "financial_health":
        "Excellent"

    }

# -----------------------------------
# Communication Protocol API
# -----------------------------------

@app.get("/protocol")
def protocol():

    return {

        "integration_protocol": "REST API",

        "authentication": "OAuth 2.0",

        "data_format": "JSON",

        "transport_layer_security": "TLS 1.2"

    }

# -----------------------------------
# API Specification
# -----------------------------------

@app.get("/api-specification")
def api_specification():

    specification = {

        "Extract API": "/extract",

        "Transform API": "/transform",

        "Analytics API": "/analytics",

        "Protocol API": "/protocol"

    }

    return specification

# -----------------------------------
# Run Server
# -----------------------------------

if __name__ == "__main__":

    import uvicorn

    uvicorn.run(app,
                host="127.0.0.1",
                port=8000)