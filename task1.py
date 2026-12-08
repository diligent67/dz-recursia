def count_digit(num, dig):
    if num < 0:
        return False
    if num < 10:
        if num == dig:
            return 1
        else:
            return 0
    last_digit = num %10
    if last_digit == dig:
        return 1 + count_digit(num//10, dig)
    else:  
        return count_digit(num//10, dig)
print(count_digit(-23,7))