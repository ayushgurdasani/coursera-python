import urllib.request, urllib.parse, urllib.error

url = input("Enter URL: ")
fh = urllib.request.urlopen(url)
counts =  dict()
for line in fh:
    words = line.decode().split()
    for word in words:
        counts[word] = counts.get(word,0) + 1
print(counts)

