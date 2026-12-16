class Solution:
    def reverseWords(self, s: str) -> str:
        

        def reverse(s):
            lists = list(s)
            left = 0 
            right = len(lists)-1
            while left <=right:
                lists[left], lists[right] = lists[right], lists[left]
                left +=1
                right-=1
            return ''.join(lists)

        reverseds = reverse(s)
        lst = reverseds.split()
        ans = []
        for s in lst:
            ans.append(reverse(s))
        
        return ' '.join(ans)
