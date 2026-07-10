string_1 = '1h 45m,360s,25m,30m 120s,2h 60s'

split_values = []
minutes_list = []
minutes = 0

for one_value in string_1.split(','):
    one_value_min = one_value.split()
    split_values.extend(one_value_min)

for one_value in split_values:
    if 'h' in one_value:
        number = one_value.replace('h', '')
        minutes_list.append(int(number) * 60)
    elif 's' in one_value:
        number = one_value.replace('s', '')
        minutes_list.append(int(number) // 60)
    elif 'm' in one_value:
        number = one_value.replace('m', '')
        minutes_list.append(int(number))
minutes = sum(minutes_list)

print(split_values)
print(minutes_list)
print(minutes)
