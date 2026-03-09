# This program takes two integers as input and finds all the armstrong numbers between them (inclusive). 
a = int(input())
b = int(input()) 

final_result = ""

for i in range(a,b+1):
    make_str = str(i)
    lenght= int(len(make_str))
    final_output = ""
    result = 0
    for count in make_str:
        result = result + (int(count) ** lenght)
    # final_output = final_output + str(result)
    if result == int(make_str):
        final_result += str(result) + " "
        
if len(final_result) != 0: 
    print(final_result)
else:
    print("-1")

#armstrong number is a number that is equal to the sum of its own digits each raised to the power of the number of digits. For example, 153 is an armstrong number because 1^3 + 5^3 + 3^3 = 153.