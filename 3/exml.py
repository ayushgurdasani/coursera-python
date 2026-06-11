import urllib.request
import xml.etree.ElementTree as ET

url = input('Enter location: ')
if len(url) < 1 : 
    url = 'https://py4e-data.dr-chuck.net/comments_2361731.xml'

print('Retrieving', url)
uh = urllib.request.urlopen(url)
data = uh.read()
print('Retrieved',len(data),'characters')
tree = ET.fromstring(data)
sum = 0

counts = tree.findall('.//count')
nums = list()
for result in counts:
    # Debug print the data :)
    
    i = result.text
    j = int(i)
    sum = sum + j
    



print('Sum:', sum)

