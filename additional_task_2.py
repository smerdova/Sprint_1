def digit_root(num):
    if num <= 9:
        return num
    str_num = str(num)
    sum = 0
    for i in range(len(str_num)):
        sum += int(str_num[i])

    return digit_root(sum)

print(digit_root(4851))
print(digit_root(97569))
print(digit_root(889987))