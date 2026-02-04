# Prayer Times by Location

A Python library to fetch accurate Islamic prayer times based on the user's current geographical location.

## Features

- **Automatic Location Detection**: Uses IP address to determine the user's latitude and longitude.
- **User Permission**: Explicitly asks the user for permission before accessing location data.
- **Accurate Prayer Times**: Integrates with the Aladhan API to provide precise prayer times for Fajr, Sunrise, Dhuhr, Asr, Maghrib, and Isha.
- **Easy to Use**: Installable as a Python package and runnable via a single command-line interface.

## Installation

1.  **Clone the repository**:

    ```bash
    git clone https://github.com/AljokerAlmsri/prayer-times-location.git
    cd prayer-times-location
    ```

2.  **Install the package**:

    ```bash
    pip install .
    ```
    This will install the `prayer-times-location` package and make the `prayer-times` command available globally.

## Usage

To run the application and get prayer times for your current location, simply execute the `prayer-times` command in your terminal:

```bash
prayer-times
```

The application will prompt you to allow location access. Type `y` and press Enter to proceed.

```
--- Islamic Prayer Times Finder ---
[!] This application needs to access your location to provide accurate prayer times.
Allow location access? (y/n): y
Location found: Latitude XX.XXXX, Longitude YY.YYYY
Fetching prayer times...

Prayer Times for Today:
-------------------------
Fajr      : HH:MM
Sunrise   : HH:MM
Dhuhr     : HH:MM
Asr       : HH:MM
Maghrib   : HH:MM
Isha      : HH:MM
-------------------------
```

## API Reference

### `prayer_times_lib.locator.get_current_location()`

Requests user permission and then fetches the current GPS coordinates (latitude, longitude) based on the user's IP address.

**Returns**:
- A tuple `(latitude, longitude)` if successful.
- `None` if permission is denied or location cannot be determined.

### `prayer_times_lib.api.get_prayer_times(latitude, longitude)`

Fetches prayer times for a given latitude and longitude using the Aladhan API.

**Parameters**:
- `latitude` (float): The latitude of the location.
- `longitude` (float): The longitude of the location.

**Returns**:
- A dictionary containing prayer times (e.g., `{'Fajr': '05:00', 'Dhuhr': '12:30', ...}`) if successful.
- `None` if there's an API error or network issue.

## Contributing

Feel free to fork the repository, open issues, or submit pull requests.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
