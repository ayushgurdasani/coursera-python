import requests
from bs4 import BeautifulSoup

# Specify the URL of the webpage you want to scrape
url = 'https://w.wiki/4wJS'

try:
    # Send an HTTP GET request to the webpage
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    
    # Store the HTML content in a variable
    html_content = response.text
    
    # Create a BeautifulSoup object to parse the HTML
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Display a snippet of the HTML content
    print(html_content[:500])
except requests.exceptions.RequestException as e:
    print(f"Error fetching the webpage: {e}")