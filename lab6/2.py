txt="this is TXT File"
upper_count=len(list(filter(str.isupper,txt)))
lower_count=len(list(filter(str.islower,txt)))
print(lower_count,upper_count)