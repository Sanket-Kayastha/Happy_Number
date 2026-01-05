def is_happy_number(num):
    seen = set()

    while num!= 1 and num not in seen:
        seen.add(num)
        num = sum(int(i)**2 for i in str(num))
    
    return num ==1 

happy_number = []

for num in range(1,101):
    if is_happy_number(num):
        happy_number.append(num)

print("Happy Number between 1 to 101: ")
print(happy_number)
