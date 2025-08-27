# Automatic Flight Finder (FlySafair)

A simple but **professionally built CLI tool** to automatically search, and select flights on [FlySafair](https://www.flysafair.co.za/).  
Although the interface is minimal, the program ensures smooth usage by validating inputs, handling common errors (like typos in criteria), and automating the process of finding flights.

---

## Features

- **Automatic login & search** on FlySafair.
- **Configurable origin and destination** (via `config.json`).
- Finds:
  - The **cheapest available flight**, or
  - The **earliest** or **latest** flight of the day.
- Defaults to **Friday departures** (customizable).
- Professionally structured with modular code (`main.py`, `find_flight.py`, `utils.py`).
- Input validation ensures smooth CLI usage.

---

## How It Works

1. The program reads the **origin, destination, and date preferences** from the `config.json` file.  
   - Example:
     ```json
     {
       "origin": "Durban",
       "destination": "Cape Town"
     }
     ```
   - You can change **departure** and **destination** here at any time.

2. By default, the system is configured to **Fridays**, since this was created for personal use where flights are most likely needed on Fridays.  
   - However, the code is **open-source**, and you are free to adjust the date logic to suit your needs.

3. When running the program:
   - You choose between:
     - `"cheap"` → Finds and selects the cheapest available flight.
     - `"time"` → Lets you choose `"early"` or `"late"` flights.
   - The system automatically selects fares and proceeds to booking.

---

## Project Structure

```
automatic_flight_finder/
│── main.py            # CLI entry point
│── find_flight.py     # Core Selenium automation logic
│── utils.py           # Helper class for date handling
│── config.json        # User configuration file
```

---

## Usage

1. **Install dependencies**  
   Make sure you have Python 3.x and install required libraries:
   ```bash
   pip install requirements.txt
   ```

2. **Edit configuration**  
   Update `config.json`:
   ```json
   {
     "origin": "Johannesburg",
     "destination": "Durban",
     "departure": ""
   }
   ```

3. **Run the program**  
   ```bash
   python main.py
   ```

4. **Choose flight option**  
   - `cheap` → Cheapest available flight  
   - `time` → Choose `"early"` or `"late"` flight of the day  

---

## Customization

- **Change default day (Friday):**  
  The `utils.py` file calculates Fridays by default. You can edit this to pick other days or a custom range.
  
- **Expand airlines:**  
  Currently works only with **FlySafair**, but you can extend `find_flight.py` to add more airlines.

---

## Notes

- Built for **personal use** to streamline frequent flight bookings.  
- Despite being a CLI tool, it is coded to **professional standards** with validation and modularity.  
- Fully **open-source**, so feel free to fork and adapt.

---

## License

This project is licensed under the MIT License – free to use, modify, and distribute.
