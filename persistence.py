def persistence(n):
    count = 0
    new_num = str(n)
    length = len(new_num)
    result = 1
    while length > 1:
        result = 1
        for num in new_num:
            result = result * int(num)
        count += 1
        new_num = str(result)
        length = len(new_num)
    return count
