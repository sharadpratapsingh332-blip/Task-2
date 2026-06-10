stocks={
    "AAPL":180,
    "TSLA":250,
    "GGOG":200
    }
names=input("enter the stock name=")
quantity=int(input("enter the quantity="))
 
investment=quantity*stocks[names] 
print("investment=",investment)