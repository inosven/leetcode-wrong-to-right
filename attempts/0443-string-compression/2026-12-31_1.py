# v1 dict 计数（答案错）
class Solution:
    def compress(self, chars: list[str]) -> int:
        ans = []
        ans.append(chars[0])
        ansdict = {chars[0]:1}
        for i in range(len(chars[1:])):
            if chars[i] == ans[-1]:
                ansdict[ans[-1]] = ansdict.get(ans[-1], 0) + 1
            else:
                ansdict[chars[i]] = ansdict.get(chars[i], 0) + 1
                ans.append(chars[i])
        
        result = []

        for c, count in ansdict.items():
            if count ==1:
                result.append(c)
            else:
                result.append((c+str(count)))
        return len(''.join(result))


# v2 读写双指针（讲后重写，对）
class Solution:
    def compress(self, chars: list[str]) -> int:
        read = write = 0
        n = len(chars)
        if n  <= 1:
            return n 

        while read < n:
            ch = chars[read]
            count = 0
            while read < n and chars[read] == ch:
                read +=1
                count +=1
            if read-1 >=0:
                chars[write] = chars[read-1]
                write +=1
            if count > 1:
                count_str = str(count)
                for i in range(len(count_str)):
                    chars[write] = count_str[i]
                    write +=1
        return write
