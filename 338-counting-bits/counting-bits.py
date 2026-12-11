class Solution:
    def countBits(self, n: int) -> list[int]:
        output=[]
        for i in range(n+1):
            count=0
            num=i
            while num>0:
                bit=num%2
                if bit==1:
                    count+=1
                num=num//2                  
            output.append(count)
        return output
