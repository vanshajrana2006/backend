#MILESTONE2

number=int(input("toatal number of distict exopenses you have"))
i=0
expense_list=[]
while(i<number):
       expense=float(input("enter the expenses"))
       expense_list.append(expense)
       i=i+1
       print(expense)
print("TOTAL EXPENSES COME TO ",sum(expense_list))