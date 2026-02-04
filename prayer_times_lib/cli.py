try:
    from .locator import get_current_location
    from .api import get_prayer_times
except ImportError:
    from prayer_times_lib.locator import get_current_location
    from prayer_times_lib.api import get_prayer_times

def main():
    print("--- Islamic Prayer Times Finder ---")
    
    # Step 1: Get location
    coords = get_current_location()
    
    if coords:
        lat, lon = coords
        print(f"Location found: Latitude {lat}, Longitude {lon}")
        
        # Step 2: Get prayer times
        print("Fetching prayer times...")
        timings = get_prayer_times(lat, lon)
        
        if timings:
            print("\nPrayer Times for Today:")
            print("-" * 25)
            # Display main prayers
            main_prayers = ['Fajr', 'Sunrise', 'Dhuhr', 'Asr', 'Maghrib', 'Isha']
            for prayer in main_prayers:
                if prayer in timings:
                    print(f"{prayer:10}: {timings[prayer]}")
            print("-" * 25)
        else:
            print("Failed to retrieve prayer times.")
    else:
        print("Could not proceed without location.")

if __name__ == "__main__":
    main()
