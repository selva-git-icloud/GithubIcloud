import json


def get_financial_data_json() -> str:
  data = [
      {"country": "india", "account": "net_income", "balance": 1000000},
      {"country": "china", "account": "net_income", "balance": 5000000},
      {"country": "hong kong", "account": "net_income", "balance": 10000000},
      {
          "country": "united kingdom",
          "account": "net_income",
          "balance": 8000000,
      },
      {
          "country": "united arab emirates",
          "account": "net_income",
          "balance": 5000000,
      },
      {"country": "malaysia", "account": "net_income", "balance": 5000000},
      {"country": "india", "account": "avg_tangible_equity", "balance": 200000},
      {"country": "china", "account": "avg_tangible_equity", "balance": 500000},
      {
          "country": "hong kong",
          "account": "avg_tangible_equity",
          "balance": 10000000,
      },
      {
          "country": "united kingdom",
          "account": "avg_tangible_equity",
          "balance": 844000,
      },
      {
          "country": "united arab emirates",
          "account": "avg_tangible_equity",
          "balance": 250000,
      },
      {
          "country": "malaysia",
          "account": "avg_tangible_equity",
          "balance": 350000,
      },
  ]
  return json.dumps(data, indent=2)