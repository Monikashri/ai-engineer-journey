n = int(input("Enter the number to find fizzbuzz.."))

def fizz_buzz(n):
    result=[]
    for i in range(1, n):
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 ==0:
            result.append("Buzz")
        else:
            result.append(i)
    return result
fizzlist= fizz_buzz(n);
print("list of number",fizzlist)

 

