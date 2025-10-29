from typing import List, Dict, Any

def sort_dicts_by_key_manual(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    Sorts in-place using insertion sort algorithm (stable).
    - data: list of dictionaries (this function returns a new list copy)
    - key: dictionary key to compare. Missing keys are treated as +infinity.
    - reverse: sort descending if True
    Returns a new list (sorted copy).
    Complexity: O(n^2) time, O(1) extra space (in-place style).
    """
    # Work on a shallow copy to avoid mutating caller's list
    arr = data.copy()
    n = len(arr)

    def get_val(d):
        return d.get(key, float('inf'))

    for i in range(1, n):
        current = arr[i]
        j = i - 1
        # Compare using get_val; for descending order, flip comparison
        while j >= 0 and ((get_val(arr[j]) > get_val(current)) ^ reverse):
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = current

    return arr


# Example usage:
if __name__ == "__main__":
    sample = [{"name":"a","age":30}, {"name":"b","age":25}, {"name":"c"}]
    print("Manual Sorted by age:", sort_dicts_by_key_manual(sample, "age"))
