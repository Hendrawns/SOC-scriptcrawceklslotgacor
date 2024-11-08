import requests
from bs4 import BeautifulSoup

# Define the base domain and suspicious keywords
base_domain = 'bappenas.go.id'
suspicious_keywords = ['slot gacor']

# Function to perform Google Search for suspicious keywords and domain
def google_search(domain, keywords):
    search_results = []
    
    for keyword in keywords:
        # Create the Google search query URL
        query = f"site:{domain} {keyword}"
        search_url = f"https://www.google.com/search?q={query}"
        
        # Send the request to Google
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
        }
        response = requests.get(search_url, headers=headers)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Find search result links
            for result in soup.find_all('a'):
                link = result.get('href')
                if link and base_domain in link:
                    search_results.append(link)
        else:
            print(f"Failed to fetch search results for '{keyword}'")
    
    return search_results

# Check if defacement detected
def check_defacement():
    results = google_search(base_domain, suspicious_keywords)
    
    if results:
        print(f"Warning: Defacement detected on these pages:\n")
        for result in results:
            print(result)
    else:
        print(f"No defacement detected for {base_domain}.")

# Run the defacement check
check_defacement()
