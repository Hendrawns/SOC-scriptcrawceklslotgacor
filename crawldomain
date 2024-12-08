import dns.resolver
import requests

# Define your main domain here
MAIN_DOMAIN = 'mydomain.com'

# Function to get subdomains using DNS resolution
def get_subdomains(domain):
    subdomains = []
    # List of possible subdomains you might want to check
    potential_subdomains = ['www', 'mail', 'blog', 'api', 'ftp', 'dev', 'staging']
    
    for sub in potential_subdomains:
        full_domain = f'{sub}.{domain}'
        try:
            # Query DNS for each potential subdomain
            dns.resolver.resolve(full_domain, 'A')  # 'A' for resolving IP address
            subdomains.append(full_domain)
            print(f"Found subdomain: {full_domain}")
        except (dns.resolver.NoAnswer, dns.resolver.NXDOMAIN) as e:
            print(f"Subdomain {full_domain} does not exist or could not be resolved: {e}")
    return subdomains

# Function to crawl the website
def crawl_website(url):
    try:
        print(f"Crawling: {url}")
        response = requests.get(url)
        if response.status_code == 200:
            print(f"Success: {url} is accessible.")
        else:
            print(f"Error: {url} returned status code {response.status_code}")
    except requests.exceptions.RequestException as e:
        print(f"Error: Failed to access {url} - {e}")

# Main function to start the crawling process
def main():
    # Discover subdomains
    subdomains = get_subdomains(MAIN_DOMAIN)
    
    if subdomains:
        print(f"Found subdomains for {MAIN_DOMAIN}: {subdomains}")
        # Crawl each subdomain
        for subdomain in subdomains:
            url = f'http://{subdomain}'
            crawl_website(url)
    else:
        print(f"No subdomains found for {MAIN_DOMAIN}")

if __name__ == '__main__':
    main()
