import dns.resolver
from googlesearch import search
import requests

# Define your main domain here
MAIN_DOMAIN = 'bappenas.go.id'

# Function to get subdomains using Google Search
def get_subdomains_google(domain):
    subdomains = set()  # Use a set to avoid duplicates
    query = f"site:{domain}"
    print(f"Searching Google for subdomains of {domain}...")
    
    try:
        for result in search(query, num_results=20):
            if domain in result:
                subdomain = result.split('/')[2]  # Extract the host part of the URL
                if subdomain.endswith(domain) and subdomain != domain:
                    subdomains.add(subdomain)
                    print(f"Found subdomain (Google): {subdomain}")
    except Exception as e:
        print(f"Error while searching Google: {e}")
    
    return subdomains

# Function to get subdomains using DNS
def get_subdomains_dns(domain):
    subdomains = set()
    potential_subdomains = ['www', 'mail', 'blog', 'api', 'ftp', 'dev', 'staging']
    
    for sub in potential_subdomains:
        full_domain = f"{sub}.{domain}"
        try:
            dns.resolver.resolve(full_domain, 'A')
            subdomains.add(full_domain)
            print(f"Found subdomain (DNS): {full_domain}")
        except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN, dns.exception.Timeout):
            pass  # Ignore subdomains that do not resolve

    return subdomains

# Function to check if the website is accessible
def check_website_accessibility(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            print(f"Accessible: {url}")
            return True
        else:
            print(f"Not accessible: {url} (status code: {response.status_code})")
            return False
    except requests.exceptions.RequestException as e:
        print(f"Error accessing {url}: {e}")
        return False

# Main function to discover and check websites
def main():
    print(f"Discovering websites for domain: {MAIN_DOMAIN}")
    
    # Discover subdomains using both Google and DNS
    google_subdomains = get_subdomains_google(MAIN_DOMAIN)
    dns_subdomains = get_subdomains_dns(MAIN_DOMAIN)
    
    all_subdomains = google_subdomains.union(dns_subdomains)
    print(f"Total subdomains found: {len(all_subdomains)}")

    # Crawl and check each subdomain
    for subdomain in all_subdomains:
        url = f"http://{subdomain}"
        if check_website_accessibility(url):
            print(f"Website is live: {url}")
        else:
            print(f"Website is down or inaccessible: {url}")

if __name__ == '__main__':
    main()
