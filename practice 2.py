def get_divisors_number(num):
    """
    return a list pf all divisors of num
    :param num: the number to check
    :return: List of all divisors of num
    """

    divisors = []
    for i in range(1, num//2 + 1):
        if num % i ==0:
            divisors.append(i)
    divisors.append(num)
    return divisors

print(get_divisors_number(100000090))