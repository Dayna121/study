vendor = {}

vvodUser = "Apple"
sum = 1000

vendor[vvodUser] = sum

vvodUser = "Intel"
sum = 100

vendor[vvodUser] = sum

vvodUser = "Apple"
sum = 500

if vvodUser in vendor:
    vendor[vvodUser] += sum
else:
    vendor[vvodUser] = sum

print(vendor)