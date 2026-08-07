#Compress String (Run-Length Encoding) – Variation
#Input: aaabbca
#Output: 3a2b1c1a
s = "aaabbca"
result = ""
count = 1
for i in range(len(s)):
 if i < len(s)-1 and s[i] == s[i+1]:
    count += 1
 else:
    result += str(count) + s[i]
 count = 1
print(result)