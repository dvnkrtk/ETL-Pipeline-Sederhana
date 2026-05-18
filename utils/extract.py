import requests
from bs4 import BeautifulSoup
from datetime import datetime

def scrape_main(base_url="https://fashion-studio.dicoding.dev/", start_page=1, total_pages=50):
    products = []
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'
    }
    
    try:
        for page in range(start_page, total_pages + 1):

            if page == 1:
                url = "https://fashion-studio.dicoding.dev/"
            else:
                url = f"https://fashion-studio.dicoding.dev/page{page}/"
                
            print(f"Mengakses: {url}")
            
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status() 
            
            soup = BeautifulSoup(response.text, 'html.parser')
            cards = soup.find_all('div', class_='collection-card')
            
            for card in cards:
                title_elem = card.find('h3', class_='product-title')
                title = title_elem.text.strip() if title_elem else None
                
                price_elem = card.find(class_='price')
                price = price_elem.text.strip() if price_elem else None
                
                rating, colors, size, gender = None, None, None, None
                
                details = card.find_all('p', style="font-size: 14px; color: #777;")
                for detail in details:
                    text = detail.text.strip()
                    if "Rating:" in text or "Rated" in text or "Invalid Rating" in text:
                        rating = text.replace("Rating: ", "").strip() if "Rating:" in text else text
                    elif "Colors" in text:
                        colors = text
                    elif "Size:" in text:
                        size = text
                    elif "Gender:" in text:
                        gender = text
                
                scraped_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
                products.append({
                    "Title": title,
                    "Price": price,
                    "Rating": rating,
                    "Colors": colors,
                    "Size": size,
                    "Gender": gender,
                    "timestamp": scraped_at
                })
                
        print(f"Selesai! Total data mentah yang terkumpul: {len(products)}")
        return products

    except Exception as e:
        print(f"An error occurred during scraping: {e}")
        return products