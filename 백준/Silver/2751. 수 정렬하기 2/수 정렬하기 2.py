import sys
input = sys.stdin.readline

N = int(input()) #숫자의 개수 입력받기.
N_list = [] #N_list이란 리스트 만들기.

for i in range(N): #N개의 숫자를 반복하기.
    N_list.append(int(input())) #N_list에 하나 씩 값을 정수로 입력받아 추가하기. 

N_list.sort() #N_list 정렬하기.

for num in N_list: #N_list에 값을 하나 씩 받아서 num에 저장.
    print(num) #num을 print()하여 값을 하나 씩 출력하기.1