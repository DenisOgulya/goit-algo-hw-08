import heapq

nums = [1, 1, 3, 4]

heapq.heapify(nums)

def Minimum_total_connection_costs(nums):
    sum = 0
    while len(nums) > 1:
        first_smallest_connection = heapq.heappop(nums)
        second_smallest_connection = heapq.heappop(nums)
        sum_of_two_shortest_cable_connections = first_smallest_connection + second_smallest_connection
        sum += sum_of_two_shortest_cable_connections
        heapq.heappush(nums, sum_of_two_shortest_cable_connections)
    return sum
print("Мінімальна можлива сума загальних витрат на зєднання кабеля:", Minimum_total_connection_costs(nums))