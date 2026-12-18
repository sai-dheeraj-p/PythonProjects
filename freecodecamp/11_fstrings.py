#F-STRINGS
a1=('-'*69)
print(a1)

#basic f-strings
person="Drj"
coins=3

message = f"\n{person} has {coins} coins left."
print(message)

#expressions inside f-strings
message = f"\n{person} has {2 * 5} coins left."
print(message)

#methods inside f-strings
message = f"\n{person.lower()} has {2 * 5} coins left."
print(message)

#accessing dictionary values
player = {"person":"Kirby", "coins":5}
message = f"\n{player['person']} has {2 * coins} coins left."
print(message)
print(a1)

#formatting decimal places
num = 10
print(f"\n2.25 times {num} is {2.25 * num:.2f}\n")

#using f-strings with for loops
for num in range(1, 11):
    print(f"2.25 times {num} is {2.25 * num:.2f}")
print(a1)

#percentage formatting
for num in range(1, 11):
    print(f"{num} divided by 4.52 is {num / 4.52:.2%}")
print(a1)

#formatting integers with commas
number = 1000000
print(f"\nNumber : {number:,}")

#formatting decimal numbers with commas
number = 1234567.891
print(f"Number : {number:,.2f}")

#padding numbers with zeros
number = 7
print(f"\nNumber : {number:03d}")

#aligning text
name = "Link"
print(f"\nLeft aligned   : |{name:<10}|")
print(f"Right aligned  : |{name:>10}|")
print(f"Center aligned : |{name:^10}|")
print(a1)

#debugging with f-strings (Python 3.8+)
name = "Drj"
coins = 3
print(f"\n{name=}")
print(f"{coins=}")

#f-strings with conditional expressions
age = 20
print(f"\nEligibility : {'Adult' if age >= 18 else 'Minor'}")
