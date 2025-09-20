
salary = 60000.0
numDependents = 3

stateTax = salary * 0.065
federalTax = salary * 0.28
dependentDeduction = salary * 0.025 * numDependents

totalWithholding = stateTax + federalTax + dependentDeduction

takeHomePay = salary - totalWithholding

print("state tax $" + str(stateTax))
print("federal tax $" + str(federalTax))
print("dependents $" + str(dependentDeduction))
print("salary $" + str(salary))
print("take-home pay $" + str(takeHomePay))

