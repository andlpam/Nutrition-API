from typing import Any, List

def do_chunks_for_api(chunk_size = 20, lst: List[Any] = []) -> list:
    if len(lst) > 0:
        return [lst[i: i + chunk_size] for i in range(0,len(lst), chunk_size)]
    return []