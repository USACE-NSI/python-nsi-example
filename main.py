import requests
from dataclasses import dataclass
from typing import List, Optional, Union
import json

# The API endpoint for USACE NSI structures
url = "https://nsi.sec.usace.army.mil/nsiapi/structures?bbox=-81.58418,30.25165,-81.58161,30.26939,-81.55898,30.26939,-81.55281,30.24998,-81.58418,30.25165"

def download_nsi_data(target_url):
    resp = requests.get(target_url)
    resp.raise_for_status()
    data = resp.json()

    props = [f['properties'] for f in data['features']]
    total_val  = sum(p['val_struct'] for p in props)
    total_sqft = sum(p['sqft'] for p in props)
    avg_sqft   = total_sqft / len(props)
    occ_types  = {p['occtype'] for p in props}

    print(f"Features: {len(props)}")
    print(f"Total Structural Value: ${total_val:,.2f}")
    print(f"Avg Sq Ft: {avg_sqft:,.2f}")
    print(f"Occupancy Types: {occ_types}")


if __name__ == "__main__":
    download_nsi_data(url)