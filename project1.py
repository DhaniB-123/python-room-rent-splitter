# Total Rent Calculator:
Rent = int(input("what is total Rent of your room/flat:"))
food = int(input("what is your monthly cost on Food:"))
Electricity_bill = int(input("Electricity units used in month:"))
charge_per_unit = int(input("what is cost per unit of electricity in your city/area:"))
persons = int(input("Enter total persons living in room/flat:"))

total_elec_bill = charge_per_unit * Electricity_bill
total_rent = (Rent + food + total_elec_bill ) / persons
print("cost on each person is",total_rent)