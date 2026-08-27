import heapq 

def solution(operations):
    answer = []
    
    # 최소힙, 최대힙 
    # 최소힙에서 삭제한 원소 집합, 최대힙에서 삭제한 원소 집합
    # 집합이므로 동일한 데이터가 2개 이상 들어가는 경우에 문제가 생길 수 있다. -> 딕셔너리로 관리? 
    # 문제에서 -> 최솟값/최댓값이 2개 이상인 경우 하나만 삭제한다. -> 동일한 데이터가 2개이상일 수 있다. 
    
    min_heap = []
    max_heap = []
    
    heap_dict = dict()
    
    for operation in operations: 
        
        command, data = operation.split()
        data = int(data)
        
        # 새로운 값 삽입
        if command == "I":
            heapq.heappush(min_heap, data)
            heapq.heappush(max_heap, -data)
            
            if data not in heap_dict:
                heap_dict[data] = 1
            else:
                heap_dict[data] += 1
                
        # 큐에서 최댓값을 삭제
        elif data == 1 and max_heap: 
            max_data = -heapq.heappop(max_heap)
            
            # 빈 큐에 데이터를 삭제하라는 연산인 경우
            if heap_dict[max_data] >= 1:
                heap_dict[max_data] -= 1
            
        # 큐에서 최솟값을 삭제
        elif data == -1 and min_heap:
            min_data = heapq.heappop(min_heap)
            
            if heap_dict[min_data] >= 1:
                heap_dict[min_data] -= 1

        # 만약 최솟힙의 루트값이 동기화 되어 있지 않다면
        while min_heap and heap_dict[min_heap[0]] == 0: 
            heapq.heappop(min_heap)
            
        # 만약 최대힙의 루트값이 동기화 되어 있지 않다면
        while max_heap and heap_dict[-max_heap[0]] == 0: 
            heapq.heappop(max_heap)
    
    if max_heap:
        answer.append(-max_heap[0])
    else:
        answer.append(0)
    
    
    if min_heap: 
        answer.append(min_heap[0])
    else:
        answer.append(0)
        
    return answer