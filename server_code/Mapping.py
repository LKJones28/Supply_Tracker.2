from typing import Dict, Optional

import anvil.http
import anvil.secrets
import anvil.server


@anvil.server.callable
def geocode_location(address: str) -> Optional[Dict[str, float]]:
  address = address.strip()
  if not address:
    return None

  api_key = anvil.secrets.get_secret("GEOCODING_DEMO_KEY")

  url = (
    "https://geocode.googleapis.com/v4/geocode/address/"
    + anvil.http.url_encode(address)
  )

  response = anvil.http.request(
    url,
    headers={"X-Goog-Api-Key": api_key},
    json=True
  )

  results = response.get("results", [])
  if not results:
    return None

  location = results[0]["location"]
  return {
    "latitude": location["latitude"],
    "longitude": location["longitude"]
  }
