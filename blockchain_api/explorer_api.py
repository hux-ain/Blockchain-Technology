import requests
import os
from dotenv import load_dotenv

load_dotenv()

ETHERSCAN_KEY = os.getenv(
    "ETHERSCAN_API_KEY"
)

def fetch_wallet_transactions(wallet):
    api_url = (
        "https://api.etherscan.io/v2/api"
        f"?chainid=1"
        f"&module=account"
        f"&action=txlist"
        f"&address={wallet}"
        f"&startblock=0"
        f"&endblock=99999999"
        f"&page=1"
        f"&offset=10"
        f"&sort=desc"
        f"&apikey={ETHERSCAN_KEY}"
    )
    
    try:
        response = requests.get(api_url)
        data = response.json()
        
        print("API Response:", data)
        
        if "result" in data:
            return data["result"]
        return []
        
    except Exception as error:
        print("Error fetching transactions:", error)
        return []
