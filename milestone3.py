#TRANSACTION
transactions=[]
i=0
number=int(input("number of transactions you want"))
while(i<number):
    transaction={
        "amount": float(input("Enter amount: ")),
        "category": input("Enter category: "),
        "description": input("Enter description: ")
                 }
    i=i+1
    transactions.append(transaction)
print(transactions)


for i in range(number):
   print("transaction",i+1)
   print("Amount:", transactions[i]["amount"])
   print("Category:", transactions[i]["category"])
   print("Description:", transactions[i]["description"])

total = 0

for i in range(number):

    total += transactions[i]["amount"]

print("\nTotal expenses:", total)

   

