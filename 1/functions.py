def computepay(h, r):
    if h <= 40:
        p = h * r
        return p
    else:
        np = 40 * r
        op = (h-40) * 1.5 * r
        p = np + op
        return p
    
hrs = input("Enter Hours:")
rate = input("Enter Rate:")
r = float(rate)
h = float(hrs)
p = computepay(h,r)
print("Pay", p)