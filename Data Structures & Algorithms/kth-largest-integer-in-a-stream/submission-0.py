class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums = sorted(nums, reverse=True)[:k]

    def add(self, val: int) -> int:
        if len(self.nums) < self.k:
            self.nums.append(val)
            self.nums.sort(reverse=True)
        elif val > self.nums[-1]:
            self.nums[-1] = val
            self.nums.sort(reverse=True)
        return self.nums[-1]
