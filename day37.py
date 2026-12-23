#Task --> "codegnan vizag" --> return how many times'n' is occured
#you can take any char -->it should tell the count of it
#it should tell max count of it
'''
data = input()
#store the result in dictionary
max_count=0
max_chars=[]
for ch in data:   #O(n)
    if ch=="":     #O(1)
        continue
    count = data.count(ch)  #O(n)
    #print(count)
    if count > max_count:  #O(1)
        max_count = count
        max_chars = [ch]
    #print(max_count)
    #print(max_chars)
    elif count == max_count and ch not in max_chars:  #ch not in max --> O(k)
        max_chars.append(ch)  #O(1)
print(max_count)
print(max_chars)


#In above case our Time Complexity has become O(n*(n+k)) -->O(n^2)
#we will optimize it to O(n) Time and Auxiliary space as O(1)
#we will assume chars are only alphabets -->26
data = input().lower()
freq = [0]*26       #O(1)
#print(freq)
for ch in data:       #counting characters --> O(n)
    if 'a' <=ch <='z':
        freq[ord(ch)-ord('a')] +=1
        #print(freq)
max_count = max(freq)  #O(26) -->O(1)
#print(max_count)
for i in range(26):
    if freq[i] == max_count:   #O(26) -->O(1)
        print(chr(i+ord('a')),max_count)
#Regardless of input string length we are always use only 26 slots
#time complexity ---> O(n),space -->O(1)

#code & dry run with dictionary

'''

data = input().lower()

freq = {}

# Count character occurrences
for ch in data:
    if ch == " ":
        continue

    freq[ch] = freq.get(ch, 0) + 1

# Find maximum count
max_count = max(freq.values())

# Print characters having maximum count
for ch, count in freq.items():
    if count == max_count:
        print(ch, max_count)






