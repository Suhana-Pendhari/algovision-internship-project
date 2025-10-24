"""
Sorting algorithms implementation with generators for step-by-step visualization.
Each algorithm yields state information for real-time visualization.
"""

from typing import List, Dict, Any, Generator, Tuple
import random
import time

def bubble_sort(data: List[int]) -> Generator[Dict[str, Any], None, None]:
    """
    Bubble Sort algorithm with step-by-step visualization.
    
    Args:
        data: List of integers to sort
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            comparisons += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [j, j + 1],
                'sorted_indices': list(range(n - i, n)),
                'step': f"Comparing {arr[j]} and {arr[j + 1]}"
            }
            
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swaps += 1
                swapped = True
                yield {
                    'data': arr.copy(),
                    'comparisons': comparisons,
                    'swaps': swaps,
                    'current_indices': [j, j + 1],
                    'sorted_indices': list(range(n - i, n)),
                    'step': f"Swapped {arr[j + 1]} and {arr[j]}"
                }
        
        if not swapped:
            break
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': swaps,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'step': "Sorting complete!",
        'complete': True
    }

def selection_sort(data: List[int]) -> Generator[Dict[str, Any], None, None]:
    """
    Selection Sort algorithm with step-by-step visualization.
    
    Args:
        data: List of integers to sort
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    for i in range(n):
        min_idx = i
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': swaps,
            'current_indices': [i],
            'sorted_indices': list(range(i)),
            'step': f"Finding minimum in unsorted portion starting at index {i}"
        }
        
        for j in range(i + 1, n):
            comparisons += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [i, j, min_idx],
                'sorted_indices': list(range(i)),
                'step': f"Comparing {arr[j]} with current minimum {arr[min_idx]}"
            }
            
            if arr[j] < arr[min_idx]:
                min_idx = j
                yield {
                    'data': arr.copy(),
                    'comparisons': comparisons,
                    'swaps': swaps,
                    'current_indices': [i, j, min_idx],
                    'sorted_indices': list(range(i)),
                    'step': f"New minimum found: {arr[min_idx]} at index {min_idx}"
                }
        
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
            swaps += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [i, min_idx],
                'sorted_indices': list(range(i + 1)),
                'step': f"Swapped {arr[min_idx]} and {arr[i]}"
            }
        else:
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [i],
                'sorted_indices': list(range(i + 1)),
                'step': f"Element {arr[i]} is already in correct position"
            }
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': swaps,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'step': "Sorting complete!",
        'complete': True
    }

def insertion_sort(data: List[int]) -> Generator[Dict[str, Any], None, None]:
    """
    Insertion Sort algorithm with step-by-step visualization.
    
    Args:
        data: List of integers to sort
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    for i in range(1, n):
        key = arr[i]
        j = i - 1
        
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': swaps,
            'current_indices': [i],
            'sorted_indices': list(range(i)),
            'step': f"Inserting {key} into sorted portion"
        }
        
        while j >= 0:
            comparisons += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [i, j],
                'sorted_indices': list(range(i)),
                'step': f"Comparing {key} with {arr[j]}"
            }
            
            if arr[j] > key:
                arr[j + 1] = arr[j]
                swaps += 1
                yield {
                    'data': arr.copy(),
                    'comparisons': comparisons,
                    'swaps': swaps,
                    'current_indices': [i, j, j + 1],
                    'sorted_indices': list(range(i)),
                    'step': f"Shifting {arr[j]} to the right"
                }
                j -= 1
            else:
                break
        
        arr[j + 1] = key
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': swaps,
            'current_indices': [j + 1],
            'sorted_indices': list(range(i + 1)),
            'step': f"Inserted {key} at position {j + 1}"
        }
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': swaps,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'step': "Sorting complete!",
        'complete': True
    }

def merge_sort(data: List[int]) -> Generator[Dict[str, Any], None, None]:
    """
    Merge Sort algorithm with step-by-step visualization.
    
    Args:
        data: List of integers to sort
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    def merge_sort_helper(arr: List[int], left: int, right: int) -> Generator[Dict[str, Any], None, None]:
        nonlocal comparisons, swaps
        
        if left < right:
            mid = (left + right) // 2
            
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [left, mid, right],
                'sorted_indices': [],
                'step': f"Dividing array from {left} to {right} at {mid}"
            }
            
            # Recursively sort left and right halves
            yield from merge_sort_helper(arr, left, mid)
            yield from merge_sort_helper(arr, mid + 1, right)
            
            # Merge the sorted halves
            yield from merge(arr, left, mid, right)
    
    def merge(arr: List[int], left: int, mid: int, right: int) -> Generator[Dict[str, Any], None, None]:
        nonlocal comparisons, swaps
        
        n1 = mid - left + 1
        n2 = right - mid
        
        # Create temporary arrays
        left_arr = arr[left:mid + 1]
        right_arr = arr[mid + 1:right + 1]
        
        i = j = 0
        k = left
        
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': swaps,
            'current_indices': list(range(left, right + 1)),
            'sorted_indices': [],
            'step': f"Merging sorted halves from {left} to {right}"
        }
        
        while i < n1 and j < n2:
            comparisons += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [left + i, mid + 1 + j],
                'sorted_indices': [],
                'step': f"Comparing {left_arr[i]} and {right_arr[j]}"
            }
            
            if left_arr[i] <= right_arr[j]:
                arr[k] = left_arr[i]
                i += 1
            else:
                arr[k] = right_arr[j]
                j += 1
            swaps += 1
            k += 1
            
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [k - 1],
                'sorted_indices': [],
                'step': f"Placed element at position {k - 1}"
            }
        
        # Copy remaining elements
        while i < n1:
            arr[k] = left_arr[i]
            i += 1
            k += 1
            swaps += 1
            
        while j < n2:
            arr[k] = right_arr[j]
            j += 1
            k += 1
            swaps += 1
    
    yield from merge_sort_helper(arr, 0, n - 1)
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': swaps,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'step': "Sorting complete!",
        'complete': True
    }

def quick_sort(data: List[int]) -> Generator[Dict[str, Any], None, None]:
    """
    Quick Sort algorithm with step-by-step visualization.
    
    Args:
        data: List of integers to sort
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    def partition(arr: List[int], low: int, high: int) -> Generator[Tuple[int, int, int], None, None]:
        nonlocal comparisons, swaps
        
        # Choose rightmost element as pivot
        pivot = arr[high]
        i = low - 1
        
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': swaps,
            'current_indices': [high],
            'sorted_indices': [],
            'step': f"Partitioning with pivot {pivot} at index {high}"
        }
        
        for j in range(low, high):
            comparisons += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [j, high, i + 1],
                'sorted_indices': [],
                'step': f"Comparing {arr[j]} with pivot {pivot}"
            }
            
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                swaps += 1
                yield {
                    'data': arr.copy(),
                    'comparisons': comparisons,
                    'swaps': swaps,
                    'current_indices': [i, j, high],
                    'sorted_indices': [],
                    'step': f"Swapped {arr[j]} and {arr[i]}"
                }
        
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        swaps += 1
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': swaps,
            'current_indices': [i + 1, high],
            'sorted_indices': [i + 1],
            'step': f"Pivot {pivot} placed at final position {i + 1}"
        }
        
        return i + 1, comparisons, swaps
    
    def quick_sort_helper(arr: List[int], low: int, high: int) -> Generator[Dict[str, Any], None, None]:
        nonlocal comparisons, swaps
        
        if low < high:
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': list(range(low, high + 1)),
                'sorted_indices': [],
                'step': f"Sorting subarray from {low} to {high}"
            }
            
            # Partition and get pivot position
            partition_gen = partition(arr, low, high)
            pivot_idx, new_comparisons, new_swaps = yield from partition_gen
            comparisons = new_comparisons
            swaps = new_swaps
            
            # Recursively sort elements before and after partition
            yield from quick_sort_helper(arr, low, pivot_idx - 1)
            yield from quick_sort_helper(arr, pivot_idx + 1, high)
    
    yield from quick_sort_helper(arr, 0, n - 1)
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': swaps,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'step': "Sorting complete!",
        'complete': True
    }

def heap_sort(data: List[int]) -> Generator[Dict[str, Any], None, None]:
    """
    Heap Sort algorithm with step-by-step visualization.
    
    Args:
        data: List of integers to sort
        
    Yields:
        Dictionary containing current state information
    """
    arr = data.copy()
    n = len(arr)
    comparisons = 0
    swaps = 0
    
    def heapify(arr: List[int], n: int, i: int) -> Generator[Dict[str, Any], None, None]:
        nonlocal comparisons, swaps
        
        largest = i
        left = 2 * i + 1
        right = 2 * i + 2
        
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': swaps,
            'current_indices': [i, left, right],
            'sorted_indices': [],
            'step': f"Heapifying node {arr[i]} at index {i}"
        }
        
        if left < n:
            comparisons += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [i, left, right],
                'sorted_indices': [],
                'step': f"Comparing {arr[largest]} with left child {arr[left]}"
            }
            
            if arr[left] > arr[largest]:
                largest = left
        
        if right < n:
            comparisons += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [i, left, right, largest],
                'sorted_indices': [],
                'step': f"Comparing {arr[largest]} with right child {arr[right]}"
            }
            
            if arr[right] > arr[largest]:
                largest = right
        
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            swaps += 1
            yield {
                'data': arr.copy(),
                'comparisons': comparisons,
                'swaps': swaps,
                'current_indices': [i, largest],
                'sorted_indices': [],
                'step': f"Swapped {arr[largest]} and {arr[i]}"
            }
            
            yield from heapify(arr, n, largest)
    
    # Build max heap
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': swaps,
        'current_indices': [],
        'sorted_indices': [],
        'step': "Building max heap"
    }
    
    for i in range(n // 2 - 1, -1, -1):
        yield from heapify(arr, n, i)
    
    # Extract elements from heap one by one
    for i in range(n - 1, 0, -1):
        arr[0], arr[i] = arr[i], arr[0]
        swaps += 1
        yield {
            'data': arr.copy(),
            'comparisons': comparisons,
            'swaps': swaps,
            'current_indices': [0, i],
            'sorted_indices': list(range(i, n)),
            'step': f"Extracted maximum {arr[i]} to position {i}"
        }
        
        yield from heapify(arr, i, 0)
    
    yield {
        'data': arr.copy(),
        'comparisons': comparisons,
        'swaps': swaps,
        'current_indices': [],
        'sorted_indices': list(range(n)),
        'step': "Sorting complete!",
        'complete': True
    }

# Algorithm registry
SORTING_ALGORITHMS = {
    "Bubble Sort": bubble_sort,
    "Selection Sort": selection_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Quick Sort": quick_sort,
    "Heap Sort": heap_sort
}
