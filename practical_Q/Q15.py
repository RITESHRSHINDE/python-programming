def check_list(numbers):
    if numbers[0] == numbers[-1]:
        return True
    else:
        return False

list1 = [10, 20, 30, 10]

print(check_list(list1))