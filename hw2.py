# class Solution(object):
#     def romanToInt(self, s):
s = "IIIIII"
roman_dict = {
    'I': 1,
    'V': 5,
    'X': 10,
    'L': 50,
    'C': 100,
    'D': 500,
    'M': 1000
}
roman_list = list(roman_dict.keys())
result = []
result_full = 0
roman = list(s)
for i in roman:
    result.append(roman_dict[i])

for i in range(0, len(roman)):
    if i < len(roman)-1:
        if result[i] >= result[i+1]:
            result_full += result[i]
        elif result[i] < result[i+1]:
            result_full -= result[i]
    elif i == len(roman)-1:
        result_full += result[i]

print(result_full)
print(len(roman))
# for i in range(len(s)-1):
