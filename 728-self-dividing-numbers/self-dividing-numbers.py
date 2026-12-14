class Solution(object):
    def selfDividingNumbers(self, left, right):
        result = []
        for num in range(left, right + 1):
            temp = num
            ok = True
            while temp > 0:
                digit = temp % 10
                if digit == 0 or num % digit != 0:
                    ok = False
                    break
                temp = temp // 10
            if ok:
                result.append(num)
        return result