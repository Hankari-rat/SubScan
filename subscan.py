import argparse
import requests
import threading
from queue import Queue

def check_subdomain(subdomain, domain, results_queue):
    url = f"http://{subdomain}.{domain}"
    try:
        response = requests.head(url, timeout=3, allow_redirects=True)
        if response.status_code < 400:
            results_queue.put(url)
    except requests.RequestException:
        pass
            
def scan_subdomains(domain, wordlist):
    print(f"[*] Loading the subddmains from '{wordlist}'...")
    
    subdomains = []
    try:
        with open(wordlist, 'r') as file:
            for line in file:
                subdomain = line.strip()
                if subdomain:
                    subdomains.append(subdomain)
    except FileNotFoundError:
        print(f"[!] Error: The wordlist file '{wordlist}' was not found.")
        return
    
    print(f"[*] Starting the scan  for {len(subdomains)} subdomains...")
    
    results_queue = Queue()
    threads = []
    
    for sub in subdomains:
        t = threading.Thread(target=check_subdomain, args=(sub, domain, results_queue))
        threads.append(t)
        t.start()
        
    for t in threads:
        t.join()
        
    found_subdomains = []
    while not results_queue.empty():
        found_subdomains.append(results_queue.get())
        
    print("="*50)
    print("---Found Subdomains---")
    if found_subdomains:
        for url in sorted(found_subdomains):
            print(f"[+] {url}")
    else:
        print("[-] No subdomains found.")
    print("="*50)

def main():
    parser = argparse.ArgumentParser(description="Subdomain Scanner")
    parser.add_argument("domain", help="The target domain to scan for subdomains")
    parser.add_argument("-w", "--wordlist", help="The wordlist file containing subdomains", required=True)
    args = parser.parse_args()
    
    scan_subdomains(args.domain, args.wordlist)

if __name__ == "__main__":
    main()