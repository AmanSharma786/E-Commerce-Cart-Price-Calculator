items = [
    {"Name" : "Pliers", "Price" : "$12.50", "InStock" : True},
    {"Name" : "Hammer", "Price" : "$25.00", "InStock" : False},
    {"Name" : "Screwdriver", "Price" : "$8.20", "InStock" : True}
    ]

def calculateAvailableTotal(items):
    total = 0
    for item in items:
        if item["InStock"]==True:
            price = float(item["Price"].replace("$", ""))
            print("Item: ", item["Name"], " | Price: ", price)
            total = total + price

    print("Total Cost: ", total)

calculateAvailableTotal(items)






