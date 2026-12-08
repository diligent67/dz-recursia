def count_numbers(data):
    if data == []:
        return 0
    count=0
    for num in data:
        if type(num) == list:
            count = count + count_numbers(num)
        else:
            count=count + 1 
    return count
print(count_numbers([2, [5,7], [], [9, [1, 3]]]))