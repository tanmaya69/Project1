def tax(salary):
    if salary<30000:
        print("5%")
    elif salary>=30000 and salary<=70000:
        print("15%")
    elif salary>70000:
        print("25%")
    else:
        print("sorry")
    
salary=int(input("enter the  salary:"))
tax_rate=tax(salary)
print(tax_rate)
