n= int(input("Enter range:"))

FizzBuzz_occurrence = 0
Buzz_occurrence = 0
Fizz_occurrence = 0

if n >0:
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            print("FizzBuzz")
            FizzBuzz_occurrence += 1
        elif i % 3 == 0:
            print("Fizz")
            Fizz_occurrence += 1
        elif i % 5 == 0:
            print("Buzz")
            Buzz_occurrence += 1
        else:
            print(i)
    print(f"\nFizz:{Fizz_occurrence}"
          f"\nBuzz:{Buzz_occurrence}"
          f"\nFizzBuzz:{FizzBuzz_occurrence}")
elif n ==0:
    print("Enter input more than 0")
else:
    print("Invalid input")


