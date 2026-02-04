import geocoder

def request_location_permission():
    """Asks the user for permission to access their location."""
    print("\n[!] This application needs to access your location to provide accurate prayer times.")
    choice = input("Allow location access? (y/n): ").strip().lower()
    return choice == 'y'

def get_current_location():
    """Fetches the current GPS coordinates using the geocoder library after permission."""
    if not request_location_permission():
        print("Permission denied by user.")
        return None
    
    try:
        g = geocoder.ip('me')
        if g.ok:
            return g.latlng
        else:
            print("Error: Could not determine location from IP.")
            return None
    except Exception as e:
        print(f"An error occurred while fetching location: {e}")
        return None
