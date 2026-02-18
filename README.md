# Texas Land Scraper

Scrapes land.com for Texas properties over 1,000 acres and exports to ArcGIS-compatible formats.

## Overview

This tool searches land.com for large properties in Texas (1,000+ acres) and extracts:
- Property title/name
- Acreage
- Price
- Location
- URL (link back to listing)
- Latitude/Longitude (for ArcGIS mapping)

Outputs to CSV format that can be imported directly into ArcGIS as map markers.

## Status

**Prototype v0.1** - Initial scraper implementation

### Known Limitations
1. land.com uses anti-scraping measures (403 Forbidden on direct requests)
2. May require browser automation (Playwright/Selenium) for production use
3. Geocoding not yet implemented (lat/lon coordinates)
4. Only scrapes first page in prototype mode

## Installation

### Requirements
- Python 3.7+
- pip

### Setup

```bash
# Install dependencies
pip3 install -r requirements.txt

# Or install manually
pip3 install requests beautifulsoup4 lxml
```

## Usage

### Basic Scraping

```bash
python3 scraper.py
```

This will:
1. Search land.com for Texas properties over 1,000 acres
2. Extract property data from the first page
3. Save results to `texas_land_properties.csv`

### Output Format

**CSV columns:**
- `title` - Property name/description
- `url` - Link to land.com listing
- `acres` - Property size in acres
- `price` - Listed price
- `location` - City/County
- `latitude` - Geographic coordinate (requires geocoding)
- `longitude` - Geographic coordinate (requires geocoding)

### Importing to ArcGIS

1. Open ArcGIS Pro
2. Go to **Map** > **Add Data** > **XY Point Data**
3. Select `texas_land_properties.csv`
4. Set coordinate system to WGS 1984 (EPSG:4326)
5. Map `longitude` to X Field, `latitude` to Y Field
6. Click OK

## Next Steps

### Phase 2 - Browser Automation
If direct scraping continues to fail (403 errors), implement Playwright:

```bash
pip3 install playwright
playwright install chromium
```

Update `scraper.py` to use browser automation instead of `requests`.

### Phase 3 - Geocoding
Add geocoding to convert addresses to lat/lon coordinates:

**Options:**
- Google Maps Geocoding API (paid, high quality)
- OpenStreetMap Nominatim (free, rate-limited)
- US Census Geocoder (free, US-only)

### Phase 4 - Full Scraping
- Implement pagination (scrape all pages)
- Add error handling and retry logic
- Rate limiting (respect robots.txt)
- Progress tracking for large scrapes

### Phase 5 - GeoJSON Export
Add `save_to_geojson()` function for native GIS format support.

## Development

### Testing

```bash
# Test first page only
python3 scraper.py

# Inspect output
cat texas_land_properties.csv
```

### Debugging

If scraping fails:
1. Check if land.com structure changed (inspect HTML)
2. Update CSS selectors in `extract_property_data()`
3. Consider browser automation approach

## Legal & Ethics

- Respect land.com's `robots.txt`
- Use rate limiting (2-3 seconds between requests)
- Don't overwhelm their servers
- Data is for personal/research use only
- Check land.com Terms of Service before large-scale scraping

## Project Structure

```
texas-land-scraper/
├── README.md           # This file
├── scraper.py          # Main scraper script
├── requirements.txt    # Python dependencies
├── .gitignore         # Git ignore rules
└── *.csv              # Output files (not tracked)
```

## Contributing

This is a prototype. Improvements needed:
- [ ] Browser automation for anti-scraping bypass
- [ ] Geocoding integration
- [ ] Full pagination support
- [ ] Data validation and cleaning
- [ ] GeoJSON export format
- [ ] Command-line arguments (--pages, --output, etc.)
- [ ] Unit tests

## License

MIT License - Use at your own risk

## Author

Built for Fugu Carbon land site selection research
