def add_no(num):
    if num>=9:
        return num+1
    total = num+1
    print(total)
    return add_no(total)
number=add_no(0)
print(number)