input = '1h 45m,360s,25m,30m 120s,2h 60s'
sum_minutes = 0
times_list = input.split(',')
for time in times_list:
    values_list = time.split()
    for value in values_list:
        int_value = int(value[0:len(value) - 1])
        if 'h' in value:
            sum_minutes += int_value * 60
        elif 's' in value:
            sum_minutes += int(int_value / 60)
        elif 'm' in value:
            sum_minutes += int_value

print(sum_minutes)