inport googlemaps

from googlemaps import Client as GoogleMaps
def get_google_maps_client(api_key: str) -> GoogleMaps:
    """
    Returns a Google Maps client instance using the provided API key.
    
    Args:
        api_key (str): Your Google Maps API key.
    
    Returns:
        GoogleMaps: An instance of the Google Maps client.
    """
    return GoogleMaps(api_key)
    
