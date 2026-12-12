import sys
input = sys.stdin.readline

N = int(input().strip())

words = list(set([input().strip() for _ in range(N)]))

words.sort(key = lambda x: (len(x), x))
    
# 계행문자 \n -> 다음줄로 넘어가라 input() sys.stdin.readline
for word in words:
    print(word)


