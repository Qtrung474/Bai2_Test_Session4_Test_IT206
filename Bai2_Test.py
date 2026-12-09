# Bài 2 - File test Session 4

def find_max(nums):
    if len(nums) == 0:
        return None
    max_val = nums[0]
    for n in nums:
        if n > max_val:
            max_val = n
    return max_val


data = [12, 45, 7, 89, 34]
print("Danh sách:", data)
print("Giá trị lớn nhất:", find_max(data))
