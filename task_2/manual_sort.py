# manual_sort.py
def sort_dicts_by_key_manual(dicts, key, reverse=False, missing_value=float('inf')):
    """
    Manual implementation that:
      - handles missing keys by assigning missing_value
      - returns a new list, uses list.copy() + list.sort() with key function
    Params:
      dicts: list of dicts
      key: the key to sort by
      reverse: whether to sort descending
      missing_value: value used for dictionaries missing the key (default: +inf so missing go last)
    """
    # shallow copy to avoid mutating original list
    data = list(dicts)
    
    def key_fn(d):
        # If the key exists, return it; else provide missing_value
        return d.get(key, missing_value)
    
    # Python's list.sort is stable and in-place; we choose stable sort for determinism
    data.sort(key=key_fn, reverse=reverse)
    return data