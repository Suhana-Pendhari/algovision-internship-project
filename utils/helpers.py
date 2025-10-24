"""
Utility functions for AlgoVision Algorithm Visualizer.
Provides helper functions for data generation, validation, and common operations.
"""

import random
import math
import time
import json
import os
from typing import List, Dict, Any, Tuple, Optional, Generator, Callable
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import *

def generate_random_data(size: int, min_val: int = 1, max_val: int = 100) -> List[int]:
    """
    Generate a list of random integers.
    
    Args:
        size: Number of elements to generate
        min_val: Minimum value (inclusive)
        max_val: Maximum value (inclusive)
        
    Returns:
        List of random integers
    """
    return [random.randint(min_val, max_val) for _ in range(size)]

def generate_sorted_data(size: int, min_val: int = 1, max_val: int = 100, 
                        reverse: bool = False) -> List[int]:
    """
    Generate a sorted list of integers.
    
    Args:
        size: Number of elements to generate
        min_val: Minimum value (inclusive)
        max_val: Maximum value (inclusive)
        reverse: If True, generate in descending order
        
    Returns:
        List of sorted integers
    """
    data = list(range(min_val, min_val + size))
    if max_val < min_val + size - 1:
        # Scale the data to fit within max_val
        scale_factor = max_val / (min_val + size - 1)
        data = [int(x * scale_factor) for x in data]
    
    if reverse:
        data.reverse()
        
    return data

def generate_partially_sorted_data(size: int, sorted_ratio: float = 0.7) -> List[int]:
    """
    Generate partially sorted data.
    
    Args:
        size: Number of elements to generate
        sorted_ratio: Ratio of elements that should be sorted (0.0 to 1.0)
        
    Returns:
        List of partially sorted integers
    """
    sorted_count = int(size * sorted_ratio)
    random_count = size - sorted_count
    
    # Generate sorted portion
    sorted_data = list(range(1, sorted_count + 1))
    
    # Generate random portion
    random_data = [random.randint(sorted_count + 1, size + 50) for _ in range(random_count)]
    
    # Combine and shuffle
    data = sorted_data + random_data
    random.shuffle(data)
    
    return data

def generate_reverse_sorted_data(size: int) -> List[int]:
    """
    Generate reverse sorted data (worst case for many algorithms).
    
    Args:
        size: Number of elements to generate
        
    Returns:
        List of reverse sorted integers
    """
    return list(range(size, 0, -1))

def generate_duplicate_data(size: int, unique_values: int = 5) -> List[int]:
    """
    Generate data with many duplicate values.
    
    Args:
        size: Number of elements to generate
        unique_values: Number of unique values to use
        
    Returns:
        List with many duplicate values
    """
    values = list(range(1, unique_values + 1))
    return [random.choice(values) for _ in range(size)]

def generate_nearly_sorted_data(size: int, swap_count: int = 5) -> List[int]:
    """
    Generate nearly sorted data with a few swaps.
    
    Args:
        size: Number of elements to generate
        swap_count: Number of random swaps to make
        
    Returns:
        List of nearly sorted integers
    """
    data = list(range(1, size + 1))
    
    for _ in range(swap_count):
        i = random.randint(0, size - 1)
        j = random.randint(0, size - 1)
        data[i], data[j] = data[j], data[i]
        
    return data

def validate_data(data: List[int]) -> bool:
    """
    Validate that data is a list of integers.
    
    Args:
        data: Data to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not isinstance(data, list):
        return False
        
    if not data:
        return False
        
    return all(isinstance(x, int) for x in data)

def is_sorted(data: List[int], reverse: bool = False) -> bool:
    """
    Check if data is sorted.
    
    Args:
        data: Data to check
        reverse: If True, check for descending order
        
    Returns:
        True if sorted, False otherwise
    """
    if not data:
        return True
        
    if reverse:
        return all(data[i] >= data[i + 1] for i in range(len(data) - 1))
    else:
        return all(data[i] <= data[i + 1] for i in range(len(data) - 1))

def calculate_inversions(data: List[int]) -> int:
    """
    Calculate the number of inversions in the data.
    
    Args:
        data: Data to analyze
        
    Returns:
        Number of inversions
    """
    inversions = 0
    n = len(data)
    
    for i in range(n):
        for j in range(i + 1, n):
            if data[i] > data[j]:
                inversions += 1
                
    return inversions

def find_target_in_sorted_data(data: List[int], target: int) -> int:
    """
    Find a target value in sorted data using binary search.
    
    Args:
        data: Sorted data to search in
        target: Value to find
        
    Returns:
        Index of target, or -1 if not found
    """
    left, right = 0, len(data) - 1
    
    while left <= right:
        mid = (left + right) // 2
        if data[mid] == target:
            return mid
        elif data[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
            
    return -1

def get_data_statistics(data: List[int]) -> Dict[str, Any]:
    """
    Get statistical information about the data.
    
    Args:
        data: Data to analyze
        
    Returns:
        Dictionary with statistics
    """
    if not data:
        return {}
        
    return {
        'size': len(data),
        'min': min(data),
        'max': max(data),
        'sum': sum(data),
        'average': sum(data) / len(data),
        'median': sorted(data)[len(data) // 2],
        'unique_values': len(set(data)),
        'is_sorted': is_sorted(data),
        'inversions': calculate_inversions(data)
    }

def create_data_visualization_info(data: List[int]) -> Dict[str, Any]:
    """
    Create information for data visualization.
    
    Args:
        data: Data to visualize
        
    Returns:
        Dictionary with visualization information
    """
    if not data:
        return {}
        
    stats = get_data_statistics(data)
    
    return {
        'data': data,
        'size': len(data),
        'range': (min(data), max(data)),
        'normalized_data': normalize_data(data),
        'color_mapping': create_color_mapping(data),
        'statistics': stats
    }

def normalize_data(data: List[int], target_min: float = 0.0, target_max: float = 1.0) -> List[float]:
    """
    Normalize data to a specific range.
    
    Args:
        data: Data to normalize
        target_min: Target minimum value
        target_max: Target maximum value
        
    Returns:
        List of normalized values
    """
    if not data:
        return []
        
    data_min = min(data)
    data_max = max(data)
    
    if data_max == data_min:
        return [target_min] * len(data)
        
    return [
        target_min + (value - data_min) * (target_max - target_min) / (data_max - data_min)
        for value in data
    ]

def create_color_mapping(data: List[int]) -> Dict[int, Tuple[int, int, int]]:
    """
    Create a color mapping for data values.
    
    Args:
        data: Data to create mapping for
        
    Returns:
        Dictionary mapping values to colors
    """
    if not data:
        return {}
        
    unique_values = sorted(set(data))
    colors = []
    
    # Generate colors using HSV color space
    for i, value in enumerate(unique_values):
        hue = (i * 360) // len(unique_values)
        rgb = hsv_to_rgb(hue, 1.0, 1.0)
        colors.append(rgb)
        
    return dict(zip(unique_values, colors))

def hsv_to_rgb(h: float, s: float, v: float) -> Tuple[int, int, int]:
    """
    Convert HSV color to RGB.
    
    Args:
        h: Hue (0-360)
        s: Saturation (0-1)
        v: Value (0-1)
        
    Returns:
        RGB tuple (0-255)
    """
    h = h / 360.0
    c = v * s
    x = c * (1 - abs((h * 6) % 2 - 1))
    m = v - c
    
    if h < 1/6:
        r, g, b = c, x, 0
    elif h < 2/6:
        r, g, b = x, c, 0
    elif h < 3/6:
        r, g, b = 0, c, x
    elif h < 4/6:
        r, g, b = 0, x, c
    elif h < 5/6:
        r, g, b = x, 0, c
    else:
        r, g, b = c, 0, x
        
    return (int((r + m) * 255), int((g + m) * 255), int((b + m) * 255))

def format_time(seconds: float) -> str:
    """
    Format time in a human-readable format.
    
    Args:
        seconds: Time in seconds
        
    Returns:
        Formatted time string
    """
    if seconds < 1:
        return f"{seconds * 1000:.2f} ms"
    elif seconds < 60:
        return f"{seconds:.2f} s"
    else:
        minutes = int(seconds // 60)
        remaining_seconds = seconds % 60
        return f"{minutes}m {remaining_seconds:.2f}s"

def format_number(number: int) -> str:
    """
    Format large numbers with commas.
    
    Args:
        number: Number to format
        
    Returns:
        Formatted number string
    """
    return f"{number:,}"

def clamp(value: float, min_val: float, max_val: float) -> float:
    """
    Clamp a value between min and max.
    
    Args:
        value: Value to clamp
        min_val: Minimum value
        max_val: Maximum value
        
    Returns:
        Clamped value
    """
    return max(min_val, min(max_val, value))

def lerp(a: float, b: float, t: float) -> float:
    """
    Linear interpolation between two values.
    
    Args:
        a: Start value
        b: End value
        t: Interpolation factor (0-1)
        
    Returns:
        Interpolated value
    """
    return a + (b - a) * t

def ease_in_out(t: float) -> float:
    """
    Ease in-out interpolation function.
    
    Args:
        t: Input value (0-1)
        
    Returns:
        Eased value (0-1)
    """
    return t * t * (3.0 - 2.0 * t)

def save_data_to_file(data: List[int], filename: str):
    """
    Save data to a JSON file.
    
    Args:
        data: Data to save
        filename: Output filename
    """
    with open(filename, 'w') as f:
        json.dump(data, f, indent=2)

def load_data_from_file(filename: str) -> List[int]:
    """
    Load data from a JSON file.
    
    Args:
        filename: Input filename
        
    Returns:
        Loaded data
    """
    try:
        with open(filename, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def create_algorithm_comparison_data(algorithm_names: List[str], 
                                   data_sizes: List[int]) -> Dict[str, Dict[int, List[float]]]:
    """
    Create data structure for algorithm comparison.
    
    Args:
        algorithm_names: List of algorithm names
        data_sizes: List of data sizes to test
        
    Returns:
        Nested dictionary with comparison data
    """
    comparison_data = {}
    
    for algorithm in algorithm_names:
        comparison_data[algorithm] = {}
        for size in data_sizes:
            comparison_data[algorithm][size] = []
            
    return comparison_data

def calculate_algorithm_complexity(algorithm: str, data_size: int) -> Dict[str, float]:
    """
    Calculate theoretical complexity for an algorithm.
    
    Args:
        algorithm: Algorithm name
        data_size: Data size
        
    Returns:
        Dictionary with complexity calculations
    """
    complexity_info = ALGORITHM_INFO.get(algorithm, {})
    time_complexity = complexity_info.get('time_complexity', 'O(n)')
    space_complexity = complexity_info.get('space_complexity', 'O(1)')
    
    # Calculate theoretical values based on complexity
    if 'O(n²)' in time_complexity:
        theoretical_time = data_size ** 2
    elif 'O(n log n)' in time_complexity:
        theoretical_time = data_size * math.log2(data_size)
    elif 'O(n)' in time_complexity:
        theoretical_time = data_size
    elif 'O(log n)' in time_complexity:
        theoretical_time = math.log2(data_size)
    else:
        theoretical_time = data_size
        
    if 'O(n)' in space_complexity:
        theoretical_space = data_size
    elif 'O(log n)' in space_complexity:
        theoretical_space = math.log2(data_size)
    else:
        theoretical_space = 1
        
    return {
        'time_complexity': time_complexity,
        'space_complexity': space_complexity,
        'theoretical_time': theoretical_time,
        'theoretical_space': theoretical_space
    }

def create_performance_report(metrics: List[Dict[str, Any]]) -> str:
    """
    Create a text report from performance metrics.
    
    Args:
        metrics: List of performance metrics
        
    Returns:
        Formatted report string
    """
    if not metrics:
        return "No performance data available."
        
    report = "Algorithm Performance Report\n"
    report += "=" * 50 + "\n\n"
    
    for metric in metrics:
        report += f"Algorithm: {metric.get('algorithm', 'Unknown')}\n"
        report += f"Data Size: {metric.get('data_size', 0)}\n"
        report += f"Execution Time: {format_time(metric.get('execution_time', 0))}\n"
        report += f"Comparisons: {format_number(metric.get('comparisons', 0))}\n"
        report += f"Swaps: {format_number(metric.get('swaps', 0))}\n"
        report += f"Steps: {format_number(metric.get('steps', 0))}\n"
        report += "-" * 30 + "\n"
        
    return report

def benchmark_data_generators() -> Dict[str, Callable[[int], List[int]]]:
    """
    Get dictionary of data generation functions for benchmarking.
    
    Returns:
        Dictionary mapping names to generator functions
    """
    return {
        'Random': generate_random_data,
        'Sorted': generate_sorted_data,
        'Reverse Sorted': generate_reverse_sorted_data,
        'Partially Sorted': generate_partially_sorted_data,
        'Nearly Sorted': generate_nearly_sorted_data,
        'Many Duplicates': generate_duplicate_data
    }

def get_optimal_data_size_for_algorithm(algorithm: str) -> int:
    """
    Get optimal data size for visualizing an algorithm.
    
    Args:
        algorithm: Algorithm name
        
    Returns:
        Recommended data size
    """
    # Different algorithms work better with different data sizes
    if algorithm in ['Bubble Sort', 'Selection Sort', 'Insertion Sort']:
        return 30  # Slower algorithms, smaller data for better visualization
    elif algorithm in ['Merge Sort', 'Quick Sort', 'Heap Sort']:
        return 50  # Faster algorithms, can handle larger data
    elif algorithm in ['Linear Search', 'Binary Search', 'Jump Search']:
        return 40  # Search algorithms work well with medium-sized data
    else:
        return 50  # Default size
