# SubScanner - A Fast Subdomain Enumeration Tool

SubScanner is a command-line tool written in Python for discovering active subdomains of a given domain. It uses a wordlist-based approach and multi-threading to perform scans quickly and efficiently, making it a valuable asset for reconnaissance in penetration testing and bug bounty hunting.

## Features

- **Multi-threaded Scanning:** Creates a separate thread for each subdomain check to maximize speed.
- **Wordlist-Based:** Allows users to provide their own wordlists for flexible enumeration.
- **Active Verification:** Verifies subdomains by checking for a valid HTTP response (`HEAD` requests are used for efficiency).
- **Clean and Simple:** A straightforward command-line interface for easy operation.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Hankari-rat/subscanner.git
    cd subscanner
    ```

2.  **(Recommended) Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install the required packages:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Get a wordlist:** A good wordlist is essential. You can find many in the [SecLists](https://github.com/danielmiessler/SecLists) repository, such as the `subdomains-top1million-5000.txt`. Download one and place it in the project folder.

## Usage

The basic syntax is:
```bash
python subscanner.py <target_domain> -w <wordlist_file>
```

### Example

Scan the domain google.com using a wordlist named subdomains.txt:
```bash    
python subscanner.py google.com -w subdomains.txt
```

## Disclaimer

This tool is intended for educational purposes and for use in authorized security testing scenarios only. Unauthorized scanning of networks is illegal. The user is responsible for all their actions.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.