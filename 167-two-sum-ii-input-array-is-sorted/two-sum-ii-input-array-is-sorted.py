class Solution(object):
    def twoSum(self, numbers, target):
        s,l=0,len(numbers)-1
        while True:
            if numbers[s]+numbers[l]==target:return [s+1,l+1]
            elif numbers[s]+numbers[l]> target:
                l-=1
            else:
                s+=1
                