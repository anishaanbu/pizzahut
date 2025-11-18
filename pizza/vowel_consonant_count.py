s = input()
v_count = 0
c_count = 0
for i in range(0,len(s),1):
    if s[i].lower() in 'aeiou':
        v_count += 1
    else:
        c_count += 1
print('Vowel count is :',v_count,
      'Consonant count is :',c_count)


