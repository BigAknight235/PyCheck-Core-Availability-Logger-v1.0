import requests
import datetime
import time

# --- Configuration ---
# Define the names of the input and output files
URL_LIST_FILE = "sites_to_check.txt"
LOG_FILE = "availability_log.txt"
# Timeout (in seconds) for the HTTP request to prevent hanging
REQUEST_TIMEOUT = 10 

# --- Core Functions ---

def check_url(url):
    """
    Attempts to make an HTTP GET request to the given URL.
    Returns a status string indicating success (HTTP code) or failure (Error message).
    """
    try:
        # Attempt to get the URL with a set timeout
        response = requests.get(url, timeout=REQUEST_TIMEOUT)
        
        # Check if the response was successful (HTTP status code 200-399)
        if 200 <= response.status_code < 400:
             return f"Status Code: {response.status_code} (Success/Redirect)"
        else:
             return f"Status Code: {response.status_code} (Error/Client/Server)"
             
    except requests.exceptions.RequestException as e:
        # Catch all common network-related exceptions (Timeout, Connection Error, DNS, etc.)
        return f"Error: Failed to connect or timed out. Details: {e.__class__.__name__}"


def read_urls():
    """
    Reads the list of URLs from the input file (sites_to_check.txt).
    Returns a list of clean, non-empty URLs.
    """
    try:
        with open(URL_LIST_FILE, 'r') as f:
            # Read lines, strip whitespace (including newline characters), and filter out empty lines
            urls = [line.strip() for line in f if line.strip()]
        return urls
    except FileNotFoundError:
        print(f"--- 🛑 ERROR: Input file '{URL_LIST_FILE}' not found. Please create it. ---")
        return []


def log_result(url, status):
    """
    Appends the check result along with a timestamp to the log file.
    """
    # Generate current timestamp in a standardized format
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] URL: {url} | Result: {status}\n"
    
    # Open the log file in append mode ('a')
    try:
        with open(LOG_FILE, 'a') as f:
            f.write(log_entry)
    except IOError:
         print(f"--- 🛑 ERROR: Could not write to log file '{LOG_FILE}'. Check permissions. ---")


# --- Main Execution ---

def main():
    """
    Controls the main flow of the script.
    """
    print("--- 🌐 Website Availability Checker Started ---")
    
    # Step 1: Read the list of URLs
    urls = read_urls()
    
    if not urls:
        print("No valid URLs found to check. Exiting.")
        return
    
    print(f"Successfully loaded {len(urls)} URL(s) from '{URL_LIST_FILE}'.\n")
    
    # Step 2: Loop through all URLs, check status, and log the result
    for i, url in enumerate(urls):
        print(f"[{i + 1}/{len(urls)}] Checking: {url}...")
        
        # Check the URL
        status = check_url(url)
        
        # Log the result
        log_result(url, status)
        
        # Provide visual feedback to the user in the console
        print(f"   -> Logged: {status}\n")
        
        # Wait a moment between checks to avoid overwhelming servers (optional but good practice)
        time.sleep(0.5) 
    
    print(f"--- ✅ Check Complete! All results appended to '{LOG_FILE}' ---")


if __name__ == "__main__":
    main()