from typing import List, Dict, Any

def sort_dicts_by_key(data: List[Dict[str, Any]], key: str, reverse: bool = False) -> List[Dict[str, Any]]:
    """
    Sorts a list of dictionaries by the given key using Python's built-in sorted().
    - data: list of dicts to sort
    - key: the dictionary key to sort by
    - reverse: whether to sort descending
    Returns a new sorted list (original list is not modified).
    """
    # Use a robust key function that returns None if key missing; None sorts before numbers/strings in Python 3,
    # so we map missing keys to a value that will be placed at the end instead.
    def safe_key(d):
        return d.get(key, float('inf'))  # missing keys treated as very large value to push them to the end

    return sorted(data, key=safe_key, reverse=reverse)


# Example usage:
if __name__ == "__main__":
    sample = [{"name":"a","age":30}, {"name":"b","age":25}, {"name":"c"}]
    print("Original:", sample)
    print("Sorted by age:", sort_dicts_by_key(sample, "age"))
