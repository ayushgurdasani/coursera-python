import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup
import ssl 

# Ignore SSL/TLS certificate errors
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input('Enter - ')
html = urllib.request.urlopen(url, context=ctx).read()
soup = BeautifulSoup(html, 'html.parser')
total_sum = 0
count = 0
# Retrieve all of the span tags
tags = soup('span')
for tag in tags:
    print(tag)
    print(tag.contents)
    x = int(tag.contents[0])
    if x > 0:
        total_sum = total_sum + x
        count += 1

print("total sum: ", total_sum)
print("count: ", count)