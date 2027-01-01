# LC 443 String Compression — for 循环 read + anchor 记段头
# 走到一段的最后一个字符时写入：字符 + （段长 > 1 时）每一位数字
# invariant：写入长度 <= 段长，所以 write 永远不超过 read，不会覆盖未读字符
# 时间 O(n)，空间 O(1)


class Solution:
    def compress(self, chars: list[str]) -> int:
        write = 0
        anchor = 0                       # 当前这一段的起点
        n = len(chars)
        for read in range(n):
            # read 是段尾：走到末尾，或下一个字符不同（短路顺序不能反）
            if read == n - 1 or chars[read + 1] != chars[read]:
                chars[write] = chars[read]
                write += 1
                count = read - anchor + 1
                if count > 1:
                    count_str = str(count)
                    for i in range(len(count_str)):
                        chars[write] = count_str[i]
                        write += 1
                anchor = read + 1
        return write
