# Development Notes

## Prototype Testing (Feb 18, 2026)

### Issue: 403 Forbidden
land.com is blocking direct HTTP requests with a 403 Forbidden error, even with browser-like headers.

**Error:**
```
Error fetching page 1: 403 Client Error: Forbidden for url: https://www.land.com/Texas/all-land/Acreage-between-1000-and-10000000/
```

### Next Steps

#### Option 1: Browser Automation (Recommended)
Use Playwright or Selenium to automate a real browser:

**Advantages:**
- Bypasses anti-scraping measures
- Handles JavaScript-rendered content
- More reliable for dynamic sites

**Implementation:**
```bash
pip3 install playwright
playwright install chromium
```

Update scraper.py to use Playwright instead of requests.

#### Option 2: Alternative Data Sources
Consider alternative approaches:
- **Zillow API** - May have similar listings
- **Realtor.com API** - Commercial real estate
- **County GIS portals** - Direct property records
- **Manual CSV export** - If land.com provides download option

#### Option 3: Proxy/VPN
Use rotating proxies or VPN to avoid blocking (less reliable, ethically gray).

### Site Structure Analysis Needed

Once we can access the site (via browser automation):
1. Inspect actual HTML structure
2. Identify correct CSS selectors for:
   - Property cards/listings
   - Acreage information
   - Price data
   - Location/coordinates
   - Property URLs
3. Update `extract_property_data()` function accordingly

### Geocoding Strategy

Since land.com may not provide lat/lon directly:

**Best option:** US Census Geocoder
- Free, no API key needed
- High quality for US addresses
- No rate limits for reasonable use
- URL: https://geocoding.geo.census.gov/geocoder/

**Alternative:** Nominatim (OpenStreetMap)
- Free, open source
- Rate limit: 1 request/second
- URL: https://nominatim.openstreetmap.org/

### ArcGIS Import Requirements

Confirmed needed fields:
- `latitude` (decimal degrees, WGS84)
- `longitude` (decimal degrees, WGS84)
- `name` or `title` (property identifier)
- `url` (link to listing)
- Additional metadata (acres, price, etc.) as attributes

### Timeline Estimate

- **Phase 1 (Prototype):** ✅ Complete (basic structure)
- **Phase 2 (Browser automation):** 2-3 hours
- **Phase 3 (Geocoding):** 1-2 hours
- **Phase 4 (Full scraping + pagination):** 2-3 hours
- **Phase 5 (Testing + refinement):** 2-4 hours

**Total:** 7-14 hours for production-ready tool

### Risk Assessment

**Technical Risks:**
- Site structure changes (requires maintenance)
- Rate limiting / IP blocking
- CAPTCHA challenges (would require manual solving)

**Legal Risks:**
- Check land.com Terms of Service
- Ensure compliance with robots.txt
- Data usage restrictions

**Mitigation:**
- Respectful rate limiting (2-3 sec delays)
- User-agent identification
- Cache results to minimize re-scraping
- Consider contacting land.com for API access
