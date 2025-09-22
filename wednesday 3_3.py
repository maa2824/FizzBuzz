def fizzbuzz(number):


    if number % 3 == 0 and number % 5 == 0:
        return "FizzBuzz"
    elif number % 3 == 0:
        return "Fizz"
    elif number % 5 == 0:
        return "Buzz"
    else:
        return str(number)


def main():

    user_input = input("Enter a number: ")

    if not user_input.isdigit():
        print("Invalid input")
        return

    print(fizzbuzz(int(user_input)))

if __name__ == "__main__":
    main()