def multiple_of_6(num):
    """
    we make the user to input a number that is a multiple of 6
    :param num: the number to check
    :return: List of all divisors of num
    """
    number = input("write a number divisible by 6")
    num_list = []
    try:
        number = int(number)
        if number % 6 == 0:
            num_list.append(number)
    except ValueError:
        print("Please enter a valid number")

    return num_list
print(multiple_of_6(6))
