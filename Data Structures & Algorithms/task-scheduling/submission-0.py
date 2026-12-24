class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_counts = Counter(tasks)
        max_count = max(task_counts.values())
        max_count_tasks = sum(1 for count in task_counts.values() if count == max_count)

        part_count = max_count - 1
        part_length = n - (max_count_tasks - 1)
        empty_slots = part_count * part_length
        available_tasks = len(tasks) - (max_count * max_count_tasks)
        idles = max(0, empty_slots - available_tasks)

        return len(tasks) + idles
