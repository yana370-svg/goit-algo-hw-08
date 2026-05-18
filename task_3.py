import heapq
from typing import List

def min_cable_connection_cost(cables: List[int]) -> int:
    # Args: cables: Список довжин кабелів (цілі додатні числа)

    if len(cables) <= 1: # Якщо кабелів 0 або 1, з'єднувати нічого
        return 0
        
    heapq.heapify(cables) # Перетворюємо список на купу 
    total_cost = 0
    
    # Поки залишається більше одного кабеля
    while len(cables) > 1:
        # Витягуємо два найкоротші кабелі 
        x1 = heapq.heappop(cables)
        x2 = heapq.heappop(cables)
        
        # Вартість їх з'єднання
        connection_cost = x1 + x2
        total_cost += connection_cost
        
        # Додаємо новий об'єднаний кабель назад у купу
        heapq.heappush(cables, connection_cost)
        
    return total_cost # Мінімальна загальна вартість з'єднання

# тестування
if __name__ == "__main__":
    lengths_of_cables = [6, 2, 8, 9]
    print(f"Довжини кабелів: {lengths_of_cables}")
    print(f"Мінімальна вартість з'єднання: {min_cable_connection_cost(lengths_of_cables)}")