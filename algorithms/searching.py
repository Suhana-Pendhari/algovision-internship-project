"""
Searching algorithms implementation with generators for step-by-step visualization.
Each algorithm yields state information for real-time visualization.
"""

from typing import List, Dict, Any, Generator, Tuple
import math

def linear_search(data: List[int], target: int) -> Generator[Dict[str, Any], None, None]:
    """
    Linear Search algorithm with step-by-step visualization.
    
    Args:
        data: List of integers to search in
        target: Value to search for
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    found_index = -1
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': [],
        'target': target,
        'step': f"Starting linear search for {target}"
    }
    
    for i in range(n):
        comparisons += 1
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': 0,
            'current_indices': [i],
            'sorted_indices': [],
            'target': target,
            'step': f"Checking element {arr[i]} at index {i}"
        }
        
        if arr[i] == target:
            found_index = i
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [i],
                'sorted_indices': [i],
                'target': target,
                'step': f"Found {target} at index {i}!",
                'found': True,
                'found_index': i,
                'complete': True
            }
            return
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': [],
        'target': target,
        'step': f"{target} not found in the array",
        'found': False,
        'found_index': -1,
        'complete': True
    }

def binary_search(data: List[int], target: int) -> Generator[Dict[str, Any], None, None]:
    """
    Binary Search algorithm with step-by-step visualization.
    Note: Assumes the input array is already sorted.
    
    Args:
        data: Sorted list of integers to search in
        target: Value to search for
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    left = 0
    right = n - 1
    found_index = -1
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'search_range': [left, right],
        'step': f"Starting binary search for {target} in sorted array"
    }
    
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': 0,
            'current_indices': [mid],
            'sorted_indices': list(range(n)),
            'target': target,
            'search_range': [left, right],
            'step': f"Checking middle element {arr[mid]} at index {mid}"
        }
        
        if arr[mid] == target:
            found_index = mid
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [mid],
                'sorted_indices': list(range(n)) + [mid],
                'target': target,
                'search_range': [left, right],
                'step': f"Found {target} at index {mid}!",
                'found': True,
                'found_index': mid,
                'complete': True
            }
            return
        elif arr[mid] < target:
            left = mid + 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [mid],
                'sorted_indices': list(range(n)),
                'target': target,
                'search_range': [left, right],
                'step': f"{arr[mid]} < {target}, searching right half"
            }
        else:
            right = mid - 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [mid],
                'sorted_indices': list(range(n)),
                'target': target,
                'search_range': [left, right],
                'step': f"{arr[mid]} > {target}, searching left half"
            }
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'search_range': [left, right],
        'step': f"{target} not found in the array",
        'found': False,
        'found_index': -1,
        'complete': True
    }

def jump_search(data: List[int], target: int) -> Generator[Dict[str, Any], None, None]:
    """
    Jump Search algorithm with step-by-step visualization.
    Note: Assumes the input array is already sorted.
    
    Args:
        data: Sorted list of integers to search in
        target: Value to search for
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    step = int(math.sqrt(n))
    prev = 0
    found_index = -1
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'step': f"Starting jump search for {target} with step size {step}"
    }
    
    # Jump ahead
    while arr[min(step, n) - 1] < target:
        comparisons += 1
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': 0,
            'current_indices': [min(step, n) - 1],
            'sorted_indices': list(range(n)),
            'target': target,
            'step': f"Jumping to index {min(step, n) - 1}, value {arr[min(step, n) - 1]} < {target}"
        }
        
        prev = step
        step += int(math.sqrt(n))
        
        if prev >= n:
            break
    
    # Linear search in the block
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'step': f"Performing linear search in block from {prev} to {min(step, n)}"
    }
    
    while prev < min(step, n):
        comparisons += 1
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': 0,
            'current_indices': [prev],
            'sorted_indices': list(range(n)),
            'target': target,
            'step': f"Checking element {arr[prev]} at index {prev}"
        }
        
        if arr[prev] == target:
            found_index = prev
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [prev],
                'sorted_indices': list(range(n)) + [prev],
                'target': target,
                'step': f"Found {target} at index {prev}!",
                'found': True,
                'found_index': prev,
                'complete': True
            }
            return
        prev += 1
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'step': f"{target} not found in the array",
        'found': False,
        'found_index': -1,
        'complete': True
    }

def interpolation_search(data: List[int], target: int) -> Generator[Dict[str, Any], None, None]:
    """
    Interpolation Search algorithm with step-by-step visualization.
    Note: Assumes the input array is already sorted and uniformly distributed.
    
    Args:
        data: Sorted list of integers to search in
        target: Value to search for
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    left = 0
    right = n - 1
    found_index = -1
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'search_range': [left, right],
        'step': f"Starting interpolation search for {target}"
    }
    
    while left <= right and arr[left] <= target <= arr[right]:
        if left == right:
            comparisons += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [left],
                'sorted_indices': list(range(n)),
                'target': target,
                'search_range': [left, right],
                'step': f"Only one element left, checking {arr[left]}"
            }
            
            if arr[left] == target:
                found_index = left
                yield {
                    'data': arr.copy(),
                    'comparisons': comparisons,
                    'swaps': 0,
                    'current_indices': [left],
                    'sorted_indices': list(range(n)) + [left],
                    'target': target,
                    'search_range': [left, right],
                    'step': f"Found {target} at index {left}!",
                    'found': True,
                    'found_index': left,
                    'complete': True
                }
                return
            break
        
        # Calculate interpolation position
        pos = left + int(((target - arr[left]) * (right - left)) / (arr[right] - arr[left]))
        comparisons += 1
        
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': 0,
            'current_indices': [pos],
            'sorted_indices': list(range(n)),
            'target': target,
            'search_range': [left, right],
            'step': f"Interpolated position {pos}, checking {arr[pos]}"
        }
        
        if arr[pos] == target:
            found_index = pos
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [pos],
                'sorted_indices': list(range(n)) + [pos],
                'target': target,
                'search_range': [left, right],
                'step': f"Found {target} at index {pos}!",
                'found': True,
                'found_index': pos,
                'complete': True
            }
            return
        elif arr[pos] < target:
            left = pos + 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [pos],
                'sorted_indices': list(range(n)),
                'target': target,
                'search_range': [left, right],
                'step': f"{arr[pos]} < {target}, searching right side"
            }
        else:
            right = pos - 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [pos],
                'sorted_indices': list(range(n)),
                'target': target,
                'search_range': [left, right],
                'step': f"{arr[pos]} > {target}, searching left side"
            }
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'search_range': [left, right],
        'step': f"{target} not found in the array",
        'found': False,
        'found_index': -1,
        'complete': True
    }

def exponential_search(data: List[int], target: int) -> Generator[Dict[str, Any], None, None]:
    """
    Exponential Search algorithm with step-by-step visualization.
    Note: Assumes the input array is already sorted.
    
    Args:
        data: Sorted list of integers to search in
        target: Value to search for
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    found_index = -1
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'step': f"Starting exponential search for {target}"
    }
    
    # If target is at first position
    if arr[0] == target:
        comparisons += 1
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': 0,
            'current_indices': [0],
            'sorted_indices': list(range(n)) + [0],
            'target': target,
            'step': f"Found {target} at index 0!",
            'found': True,
            'found_index': 0,
            'complete': True
        }
        return
    
    # Find range for binary search
    i = 1
    while i < n and arr[i] <= target:
        comparisons += 1
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': 0,
            'current_indices': [i],
            'sorted_indices': list(range(n)),
            'target': target,
            'step': f"Exponentially expanding search range to index {i}, value {arr[i]}"
        }
        i *= 2
    
    # Binary search in the found range
    left = i // 2
    right = min(i, n - 1)
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'search_range': [left, right],
        'step': f"Performing binary search in range [{left}, {right}]"
    }
    
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': 0,
            'current_indices': [mid],
            'sorted_indices': list(range(n)),
            'target': target,
            'search_range': [left, right],
            'step': f"Binary search: checking {arr[mid]} at index {mid}"
        }
        
        if arr[mid] == target:
            found_index = mid
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': 0,
                'current_indices': [mid],
                'sorted_indices': list(range(n)) + [mid],
                'target': target,
                'search_range': [left, right],
                'step': f"Found {target} at index {mid}!",
                'found': True,
                'found_index': mid,
                'complete': True
            }
            return
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': 0,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'target': target,
        'search_range': [left, right],
        'step': f"{target} not found in the array",
        'found': False,
        'found_index': -1,
        'complete': True
    }

# Algorithm registry
SEARCHING_ALGORITHMS = {
    "Linear Search": linear_search,
    "Binary Search": binary_search,
    "Jump Search": jump_search,
    "Interpolation Search": interpolation_search,
    "Exponential Search": exponential_search
}
