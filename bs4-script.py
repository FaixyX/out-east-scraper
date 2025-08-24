import json
import requests
from bs4 import BeautifulSoup
import time
import os

def load_property_links():
    """Load property links from the JSON file"""
    try:
        with open('data/property_links.json', 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("Error: property_links.json not found. Run script.py first to generate the links.")
        return []

def scrape_property_page(url):
    """Scrape data from a single property page"""
    try:
        # Add delay to be respectful to the server
        time.sleep(1)
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'
        }
        
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Extract basic property information
        property_data = {
            'url': url,
            'title': '',
            'price': '',
            'description': '',
            'details': {},
            'images': [],
            'agent': {
                'name': '',
                'company': '',
                'phone': ''
            },
            'price_history': []
        }
        
        # Get page title
        title_tag = soup.find('title')
        if title_tag:
            property_data['title'] = title_tag.get_text(strip=True)
        
        # Get price (common selectors for real estate sites)
        price_selectors = [
            '.price', '.listing-price', '.property-price', 
            '[class*="price"]', '[class*="Price"]'
        ]
        for selector in price_selectors:
            price_elem = soup.select_one(selector)
            if price_elem:
                property_data['price'] = price_elem.get_text(strip=True)
                break
        
        # Get description
        desc_selectors = [
            '.description', '.property-description', '.listing-description',
            '[class*="description"]', '[class*="Description"]'
        ]
        for selector in desc_selectors:
            desc_elem = soup.select_one(selector)
            if desc_elem:
                property_data['description'] = desc_elem.get_text(strip=True)
                break
        
        # Get property details (bedrooms, bathrooms, etc.)
        detail_selectors = [
            '.property-details', '.listing-details', '.details',
            '[class*="detail"]', '[class*="Detail"]'
        ]
        for selector in detail_selectors:
            detail_elem = soup.select_one(selector)
            if detail_elem:
                # Extract key-value pairs if they exist
                detail_items = detail_elem.find_all(['dt', 'dd', 'li', 'span'])
                for item in detail_items:
                    text = item.get_text(strip=True)
                    if ':' in text:
                        key, value = text.split(':', 1)
                        property_data['details'][key.strip()] = value.strip()
        
        # Get agent information using specific selectors
        agent_name_selector = '#ListingDetails-react-component-5c572c01-726d-4ec5-8161-9c013db90783 > div > div > div.ListingDetails-agents > div.ListingDetails-agent > div > div > div:nth-child(2) > div.AgentBox-fullName > a'
        agent_company_selector = '#ListingDetails-react-component-5c572c01-726d-4ec5-8161-9c013db90783 > div > div > div.ListingDetails-agents > div.ListingDetails-agent > div > div > div:nth-child(2) > div.AgentBox-company'
        agent_phone_selector = '#ListingDetails-react-component-5c572c01-726d-4ec5-8161-9c013db90783 > div > div > div.ListingDetails-agents > div.ListingDetails-agent > div > div > div:nth-child(2) > div.AgentBox-phoneNumber'
        
        # Try to get agent name
        agent_name_elem = soup.select_one(agent_name_selector)
        if agent_name_elem:
            property_data['agent']['name'] = agent_name_elem.get_text(strip=True)
        
        # Try to get agent company
        agent_company_elem = soup.select_one(agent_company_selector)
        if agent_company_elem:
            property_data['agent']['company'] = agent_company_elem.get_text(strip=True)
        
        # Try to get agent phone
        agent_phone_elem = soup.select_one(agent_phone_selector)
        if agent_phone_elem:
            property_data['agent']['phone'] = agent_phone_elem.get_text(strip=True)
        
        # Get price history
        price_history_selector = '#PriceHistory-react-component-a8632c28-b00a-4abe-a729-6fd618e7038d'
        price_history_elem = soup.select_one(price_history_selector)
        if price_history_elem:
            # Find the table with price history
            price_table = price_history_elem.find('table', class_='Table')
            if price_table:
                rows = price_table.find_all('tr')
                for row in rows[1:]:  # Skip header row
                    cells = row.find_all(['th', 'td'])
                    if len(cells) >= 3:
                        date = cells[0].get_text(strip=True)
                        event = cells[1].get_text(strip=True)
                        price = cells[2].get_text(strip=True)
                        property_data['price_history'].append({
                            'date': date,
                            'event': event,
                            'price': price
                        })
        
        # Get images
        img_tags = soup.find_all('img')
        for img in img_tags:
            src = img.get('src') or img.get('data-src')
            if src and ('property' in src.lower() or 'home' in src.lower() or 'listing' in src.lower()):
                if src.startswith('//'):
                    src = 'https:' + src
                elif src.startswith('/'):
                    src = 'https://outeast.com' + src
                property_data['images'].append(src)
        
        return property_data
        
    except Exception as e:
        print(f"Error scraping {url}: {str(e)}")
        return {'url': url, 'error': str(e)}

def main():
    """Main function to scrape all property pages"""
    print("Loading property links...")
    property_links = load_property_links()
    
    if not property_links:
        return
    
    print(f"Found {len(property_links)} properties to scrape")
    
    # Create data directory if it doesn't exist
    os.makedirs('data', exist_ok=True)
    
    # Initialize or load existing data
    output_file = 'data/scraped_properties.json'
    scraped_data = []
    
    # Check if output file already exists and load existing data
    if os.path.exists(output_file):
        try:
            with open(output_file, 'r') as f:
                scraped_data = json.load(f)
            print(f"Loaded {len(scraped_data)} existing properties from {output_file}")
        except json.JSONDecodeError:
            print("Warning: Could not parse existing file, starting fresh")
            scraped_data = []
    
    # Scrape each property
    for i, property_info in enumerate(property_links, 1):
        print(f"Scraping property {i}/{len(property_links)}: {property_info.get('address', 'Unknown')}")
        
        property_data = scrape_property_page(property_info['link'])
        
        # Add the original info from our JSON
        property_data.update({
            'id': property_info.get('id'),
            'address': property_info.get('address')
        })
        
        # Add to our data list
        scraped_data.append(property_data)
        
        # Save data after each property (incremental saving)
        with open(output_file, 'w') as f:
            json.dump(scraped_data, f, indent=4)
        
        print(f"  ✓ Saved data for {property_info.get('address', 'Unknown')}")
        
        # Progress update
        if i % 5 == 0:
            print(f"Progress: {i}/{len(property_links)} properties scraped and saved")
    
    print(f"\nScraping complete! Total data saved for {len(scraped_data)} properties to {output_file}")
    
    # Show sample of what we got
    if scraped_data:
        print("\nSample of scraped data:")
        sample = scraped_data[0]
        print(f"Title: {sample.get('title', 'N/A')}")
        print(f"Price: {sample.get('price', 'N/A')}")
        print(f"Images found: {len(sample.get('images', []))}")
        print(f"Details: {len(sample.get('details', {}))}")
        
        # Show agent information
        agent = sample.get('agent', {})
        print(f"Agent: {agent.get('name', 'N/A')}")
        print(f"Company: {agent.get('company', 'N/A')}")
        print(f"Phone: {agent.get('phone', 'N/A')}")
        
        # Show price history
        price_history = sample.get('price_history', [])
        print(f"Price history entries: {len(price_history)}")
        if price_history:
            print("Latest price change:")
            latest = price_history[0]
            print(f"  {latest.get('date', 'N/A')} - {latest.get('event', 'N/A')} - {latest.get('price', 'N/A')}")

if __name__ == "__main__":
    main()
