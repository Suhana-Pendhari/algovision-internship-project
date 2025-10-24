"""
Configuration constants and settings for AlgoVision Algorithm Visualizer.
"""

# Window settings
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
FPS = 60

# Default values
DEFAULT_DATA_SIZE = 50
DEFAULT_SPEED = 3
DEFAULT_THEME = "dark"

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
ORANGE = (255, 165, 0)
PURPLE = (128, 0, 128)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
GRAY = (128, 128, 128)
LIGHT_GRAY = (200, 200, 200)
DARK_GRAY = (64, 64, 64)

# Color themes
THEMES = {
    "dark": {
        "background": (20, 20, 20),
        "panel": (40, 40, 40),
        "border": (80, 80, 80),
        "text": (255, 255, 255),
        "primary": (0, 150, 255),
        "secondary": (255, 100, 100),
        "accent": (100, 255, 100),
        "highlight": (255, 255, 0),
        "sorted": (0, 255, 0),
        "comparing": (255, 165, 0),
        "swapping": (255, 0, 0)
    },
    "neon": {
        "background": (10, 10, 30),
        "panel": (20, 20, 50),
        "border": (0, 255, 255),
        "text": (0, 255, 255),
        "primary": (255, 0, 255),
        "secondary": (0, 255, 0),
        "accent": (255, 255, 0),
        "highlight": (255, 0, 0),
        "sorted": (0, 255, 255),
        "comparing": (255, 0, 255),
        "swapping": (255, 255, 0)
    },
    "nature": {
        "background": (34, 139, 34),
        "panel": (107, 142, 35),
        "border": (139, 69, 19),
        "text": (255, 255, 255),
        "primary": (0, 100, 0),
        "secondary": (255, 140, 0),
        "accent": (255, 215, 0),
        "highlight": (255, 69, 0),
        "sorted": (0, 255, 127),
        "comparing": (255, 165, 0),
        "swapping": (255, 99, 71)
    },
    "terminal": {
        "background": (0, 0, 0),
        "panel": (0, 0, 0),
        "border": (0, 255, 0),
        "text": (0, 255, 0),
        "primary": (0, 255, 0),
        "secondary": (255, 255, 0),
        "accent": (255, 0, 255),
        "highlight": (255, 0, 0),
        "sorted": (0, 255, 0),
        "comparing": (255, 255, 0),
        "swapping": (255, 0, 0)
    }
}

# Visualization modes
VISUALIZATION_MODES = {
    "bars": "Bar Chart",
    "dots": "Scatter Plot",
    "circular": "Circular Array"
}

# Algorithm information
ALGORITHM_INFO = {
    "Bubble Sort": {
        "time_complexity": "O(n²)",
        "space_complexity": "O(1)",
        "description": "Repeatedly steps through the list, compares adjacent elements and swaps them if they are in the wrong order."
    },
    "Selection Sort": {
        "time_complexity": "O(n²)",
        "space_complexity": "O(1)",
        "description": "Finds the minimum element from the unsorted portion and moves it to the beginning."
    },
    "Insertion Sort": {
        "time_complexity": "O(n²)",
        "space_complexity": "O(1)",
        "description": "Builds the final sorted array one item at a time by inserting each element into its correct position."
    },
    "Merge Sort": {
        "time_complexity": "O(n log n)",
        "space_complexity": "O(n)",
        "description": "Divides the array into two halves, recursively sorts them, and then merges the sorted halves."
    },
    "Quick Sort": {
        "time_complexity": "O(n log n) average, O(n²) worst",
        "space_complexity": "O(log n)",
        "description": "Picks a pivot element and partitions the array around the pivot, then recursively sorts the sub-arrays."
    },
    "Heap Sort": {
        "time_complexity": "O(n log n)",
        "space_complexity": "O(1)",
        "description": "Builds a max heap from the array and repeatedly extracts the maximum element."
    },
    "Linear Search": {
        "time_complexity": "O(n)",
        "space_complexity": "O(1)",
        "description": "Sequentially checks each element of the list until a match is found or the list ends."
    },
    "Binary Search": {
        "time_complexity": "O(log n)",
        "space_complexity": "O(1)",
        "description": "Searches a sorted array by repeatedly dividing the search interval in half."
    },
    "Jump Search": {
        "time_complexity": "O(√n)",
        "space_complexity": "O(1)",
        "description": "Searches by jumping ahead by fixed steps and then performing linear search in the block."
    }
}

# Algorithm mappings (removed - using actual function objects from algorithm modules)

# UI settings
BUTTON_HEIGHT = 40
SLIDER_HEIGHT = 20
DROPDOWN_HEIGHT = 30
PANEL_PADDING = 10
BORDER_WIDTH = 2

# Animation settings
ANIMATION_DURATION = 0.1  # seconds
TRANSITION_EASING = "ease_in_out"

# Performance settings
MAX_DATA_SIZE = 500
MIN_DATA_SIZE = 5
MAX_SPEED = 20
MIN_SPEED = 1

# File paths
SOUNDS_DIR = "sounds"
THEMES_DIR = "themes"
EXPORT_DIR = "exports"
