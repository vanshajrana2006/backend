#MILESTONE 1 FOR THE  TRACKER OF THE FINANCES
name =input("enter your name\n")
income =float(input("enter your income\n"))
expenses= float(input("what are your total amount of expenses on monthly basis\n"))
remaining_balance=income-expenses
print(remaining_balance)
if(remaining_balance>0):
    print(f"Congratualtions! {name} some money is saved\n")
elif(remaining_balance==0):
    print(f"{name}'s expenses and income are the same\n")
else:
    print(f"{name} need to reduce the expenses as these have exceeded the income")


#MILESTON22

number=int(input("toatal number of distict exopenses you have"))
i=0
l=[]
while(i<number):
       expense=int(input("enter the expenses"))
       l.append(expense)
       print(expense)
       i=i+1
print(sum(l))