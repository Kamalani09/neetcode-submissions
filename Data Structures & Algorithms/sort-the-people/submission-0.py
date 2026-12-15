class Solution:
    def sortPeople(self, names: List[str], heights: List[int]) -> List[str]:
        idx = sorted(range(len(names)), key=lambda i: heights[i], reverse=True)
        return [names[i] for i in idx]