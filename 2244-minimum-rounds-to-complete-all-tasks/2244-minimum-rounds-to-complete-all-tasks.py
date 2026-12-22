class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        op=0
        count={}
        for i in tasks:
            if i in count:
                count[i]=count[i]+1
            else:
                count[i]=1
        for j in range(len(tasks)):
            i=tasks[j]
            if i in count:
                if count[i]==2:
                    op=op+1
                    del count[i]
                elif count[i]==3:
                    op=op+1
                    del count[i]
                elif count[i]>3:
                    if count[i]%2==0 and count[i]%3==0:
                        count[i]=count[i]-3
                        op=op+1
                    elif count[i]%2==0 and count[i]%3!=0:
                        count[i]=count[i]-2
                        op=op+1
                    else:
                        count[i]=count[i]-3
                        op=op+1
                else:
                    continue
        if len(count)!=0:
            return -1
        else:
            return op

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna