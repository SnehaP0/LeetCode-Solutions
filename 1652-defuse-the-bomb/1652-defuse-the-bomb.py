class Solution:
    def decrypt(self, code: list[int], k: int) -> list[int]:
        if k==0:
            for i in range(len(code)):
                code[i]=0
            return code
        elif k>0:
            list1=[]
            for i in range(len(code)):
                j=i+1
                m=0
                sums=0
                while m<k:
                    sums=sums+code[(j+m)%len(code)]
                    m=m+1
                list1.append(sums)
            return list1
        else:
            list2=[]
            for i in range(len(code)):
                j=i-1
                sums=0
                m=0
                while m>k:
                    sums=sums+code[(j+m)%len(code)]
                    m=m-1
                list2.append(sums)
            return list2



                
                


                
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna