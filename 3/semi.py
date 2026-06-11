# Fetch JSON data from a URL and convert it into a Python dictionary using json.loads()
# Access the "comments" list inside the dictionary and iterate through each item
# Extract the "count" value from each comment and compute the total sum

import urllib.request
import json

url = input('Enter location: ')
if len(url) < 1 : 
    url = 'https://py4e-data.dr-chuck.net/comments_2361732.json'

print('Retrieving', url)
uh = urllib.request.urlopen(url)
data = uh.read()
print('Retrieved',len(data),'characters')

info = json.loads(data)
print('User count:', len(info))
count = 0
sum = 0
print(info)
for item in info["comments"]:
    print(item)
    sum = sum + item["count"]

print(sum)