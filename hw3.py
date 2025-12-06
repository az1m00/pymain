numbers = {}
def missnum(numbers):
        n = len(numbers)
        exsum = n * (n + 1) // 2
        sum1 = sum(numbers)
        missnum = exsum - sum1
        return missnum
print(missnum([1, 2, 6]))