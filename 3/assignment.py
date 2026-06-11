"""Assignment Summary: Finding Numbers in a Haystack
The objective is to parse a text file containing random numbers,
extract those numbers using regular expressions, and calculate their total sum."""

import re
# Open the file and read the contents
hand = open("regex_sum_2361727.txt")
total_sum = 0
count = 0

for line in hand:
    # Use re.findall to look for integers '[0-9]+'
    # This returns a list of strings
    line = line.rstrip()
    stuff = re.findall('([0-9]+)', line)
    # If no numbers are found, move to the next line
    if len(stuff) == 0: continue
    # Convert each string in the list to an integer and add to sum
    for num in stuff:
        total_sum += int(num)
        count += 1

print(f"There are {count} values with a sum of{total_sum}")
