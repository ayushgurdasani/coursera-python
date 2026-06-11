from urllib.request import urlopen
from bs4 import BeautifulSoup
import ssl

# Ignore SSL certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Enter URL: ') # http://py4e-data.dr-chuck.net
count = int(input('Enter count: ')) # 4
pos = int(input('Enter position: ')) # 3

print('Retrieving:', url)

# Loop 'count' times to follow the chain of links
for i in range(count):
    html = urlopen(url, context=ctx).read()
    soup = BeautifulSoup(html, "html.parser")
    
    # Retrieve all anchor tags
    tags = soup('a')
    
    # Select the tag at the specific position (adjusting for 0-indexing)
    target_tag = tags[pos-1]
    
    # Update the url for the next iteration of the loop
    url = target_tag.get('href', None)
    
    # Extract the name for the final result
    name = target_tag.contents[0]
    
    print('Retrieving:', url)

print('Last name in sequence:', name)
