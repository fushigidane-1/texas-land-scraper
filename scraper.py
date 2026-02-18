#!/usr/bin/env python3
"""
Texas Land Scraper - Prototype
Scrapes land.com for Texas properties over 1,000 acres
Exports to CSV format compatible with ArcGIS
"""

import requests
from bs4 import BeautifulSoup
import csv
import time
import json
from urllib.parse import urljoin

# User agent to mimic a real browser
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
    'Accept-Language': 'en-US,en;q=0.5',
    'Accept-Encoding': 'gzip, deflate',
    'Connection': 'keep-alive',
    'Upgrade-Insecure-Requests': '1'
}

BASE_URL = 'https://www.land.com'
SEARCH_URL = f'{BASE_URL}/Texas/all-land/Acreage-between-1000-and-10000000/'

def scrape_search_results(url, max_pages=1):
    """Scrape property listings from search results"""
    properties = []
    session = requests.Session()
    
    for page in range(1, max_pages + 1):
        page_url = f"{url}?page={page}" if page > 1 else url
        print(f"Scraping page {page}: {page_url}")
        
        try:
            response = session.get(page_url, headers=HEADERS, timeout=10)
            response.raise_for_status()
            
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Find property listings (structure may need adjustment based on actual HTML)
            # This is a placeholder - will need to inspect actual site structure
            listings = soup.find_all('div', class_='property-card') or \
                      soup.find_all('article') or \
                      soup.find_all('div', class_='listing')
            
            if not listings:
                print(f"No listings found on page {page}. Site structure may have changed.")
                print("First 500 chars of page:")
                print(response.text[:500])
                break
            
            for listing in listings:
                prop = extract_property_data(listing)
                if prop:
                    properties.append(prop)
            
            print(f"Found {len(listings)} listings on page {page}")
            
            # Be respectful with rate limiting
            time.sleep(2)
            
        except requests.exceptions.RequestException as e:
            print(f"Error fetching page {page}: {e}")
            break
    
    return properties

def extract_property_data(listing):
    """Extract property data from a listing element"""
    try:
        # This structure is a guess - will need to inspect actual HTML
        # Common patterns on real estate sites:
        
        # Try to find link
        link_elem = listing.find('a', href=True)
        url = urljoin(BASE_URL, link_elem['href']) if link_elem else None
        
        # Try to find title
        title_elem = listing.find(['h2', 'h3', 'h4']) or listing.find(class_=['title', 'name', 'heading'])
        title = title_elem.get_text(strip=True) if title_elem else 'Unknown'
        
        # Try to find acreage
        acres_text = listing.get_text()
        acres = extract_number_from_text(acres_text, ['acre', 'ac'])
        
        # Try to find price
        price_elem = listing.find(class_=['price']) or listing.find('span', string=lambda t: t and '$' in t)
        price = price_elem.get_text(strip=True) if price_elem else 'Unknown'
        
        # Try to find location
        location_elem = listing.find(class_=['location', 'address', 'city'])
        location = location_elem.get_text(strip=True) if location_elem else 'Unknown'
        
        return {
            'title': title,
            'url': url,
            'acres': acres,
            'price': price,
            'location': location,
            'latitude': None,  # Will need geocoding
            'longitude': None  # Will need geocoding
        }
    except Exception as e:
        print(f"Error extracting property data: {e}")
        return None

def extract_number_from_text(text, keywords):
    """Extract numeric value from text near keywords"""
    import re
    for keyword in keywords:
        pattern = r'([\d,\.]+)\s*' + keyword
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1).replace(',', ''))
    return None

def save_to_csv(properties, filename='texas_land_properties.csv'):
    """Save properties to CSV format for ArcGIS import"""
    if not properties:
        print("No properties to save")
        return
    
    fieldnames = ['title', 'url', 'acres', 'price', 'location', 'latitude', 'longitude']
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(properties)
    
    print(f"Saved {len(properties)} properties to {filename}")

def save_to_geojson(properties, filename='texas_land_properties.geojson'):
    """Save properties to GeoJSON format for ArcGIS import"""
    features = []
    
    for prop in properties:
        if prop['latitude'] and prop['longitude']:
            feature = {
                'type': 'Feature',
                'geometry': {
                    'type': 'Point',
                    'coordinates': [prop['longitude'], prop['latitude']]
                },
                'properties': {
                    'title': prop['title'],
                    'url': prop['url'],
                    'acres': prop['acres'],
                    'price': prop['price'],
                    'location': prop['location']
                }
            }
            features.append(feature)
    
    geojson = {
        'type': 'FeatureCollection',
        'features': features
    }
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(geojson, f, indent=2)
    
    print(f"Saved {len(features)} properties with coordinates to {filename}")

def main():
    """Main scraper function"""
    print("Texas Land Scraper - Prototype")
    print("=" * 50)
    print(f"Searching: {SEARCH_URL}")
    print(f"Target: Properties over 1,000 acres in Texas")
    print()
    
    # Scrape first page only for prototype
    properties = scrape_search_results(SEARCH_URL, max_pages=1)
    
    if properties:
        save_to_csv(properties)
        # save_to_geojson(properties)  # Uncomment after geocoding
        
        print()
        print(f"Prototype complete. Found {len(properties)} properties.")
        print("Next steps:")
        print("1. Inspect CSV to verify data structure")
        print("2. Add geocoding for lat/lon coordinates")
        print("3. Expand to multiple pages")
        print("4. Handle pagination and error cases")
    else:
        print("No properties found. Site may require browser automation (Playwright).")
        print("Check scraper.py and adjust selectors based on actual HTML structure.")

if __name__ == '__main__':
    main()
