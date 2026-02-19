def calculate_due(bill, paid):
    due = paid - bill
    return due
total_bill = float(input("Enter the total bill amount: "))
amount_paid = float(input("Enter the amount paid by customer: "))
change = calculate_due(bill=total_bill, paid=amount_paid)
if change < 0:
    print("The customer still owes: " + str(abs(change)))
else:
    print("The change to return is: " + str(change))