"""
Visualization renderer for AlgoVision Algorithm Visualizer.
Handles all Pygame drawing operations, themes, and visualization modes.
"""

import pygame
import math
from typing import List, Dict, Any, Tuple, Optional
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import *

class Renderer:
    """Handles all visualization rendering for the algorithm visualizer."""
    
    def __init__(self, screen: pygame.Surface):
        """
        Initialize the renderer.
        
        Args:
            screen: Pygame surface to render on
        """
        self.screen = screen
        self.current_theme = "dark"
        self.visualization_mode = "bars"
        self.font = pygame.font.Font(None, 24)
        self.small_font = pygame.font.Font(None, 18)
        self.large_font = pygame.font.Font(None, 32)
        
        # Animation state
        self.animation_time = 0
        self.animation_duration = 0.1
        
        # Visualization parameters (adjusted for navigation bar)
        self.margin_x = 50
        self.margin_y = 100  # Start below navigation bar (moved down)
        self.visualization_width = screen.get_width() - 2 * self.margin_x
        self.visualization_height = screen.get_height() - self.margin_y - 200
        
    def set_theme(self, theme: str):
        """Set the current visualization theme."""
        if theme in THEMES:
            self.current_theme = theme
            
    def set_visualization_mode(self, mode: str):
        """Set the current visualization mode."""
        if mode in VISUALIZATION_MODES:
            self.visualization_mode = mode
            
    def update_dimensions(self, width: int, height: int):
        """Update visualization dimensions for window resize."""
        self.visualization_width = width - 2 * self.margin_x
        self.visualization_height = height - self.margin_y - 200
            
    def render_data(self, data: List[int], step: int, comparisons: int, 
                   swaps: int, elapsed_time: float, 
                   current_indices: List[int] = None, 
                   sorted_indices: List[int] = None,
                   target: Optional[int] = None,
                   search_range: List[int] = None,
                   found_index: Optional[int] = None):
        """
        Render the data visualization.
        
        Args:
            data: List of integers to visualize
            step: Current algorithm step
            comparisons: Number of comparisons made
            swaps: Number of swaps made
            elapsed_time: Time elapsed since start
            current_indices: Indices currently being compared/processed
            sorted_indices: Indices that are already sorted
            target: Target value for search algorithms
            search_range: Range being searched (for binary search, etc.)
            found_index: Index where target was found
        """
        if current_indices is None:
            current_indices = []
        if sorted_indices is None:
            sorted_indices = []
        if search_range is None:
            search_range = []
            
        # Clear visualization area
        viz_rect = pygame.Rect(
            self.margin_x, self.margin_y,
            self.visualization_width, self.visualization_height
        )
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['background'], viz_rect)
        
        # Render based on visualization mode
        if self.visualization_mode == "bars":
            self._render_bars(data, current_indices, sorted_indices, target, found_index, search_range)
        elif self.visualization_mode == "dots":
            self._render_dots(data, current_indices, sorted_indices, target, found_index, search_range)
        elif self.visualization_mode == "circular":
            self._render_circular(data, current_indices, sorted_indices, target, found_index, search_range)
            
        # Render step information
        self._render_step_info(step, comparisons, swaps, elapsed_time, target, found_index)
        
    def _render_bars(self, data: List[int], current_indices: List[int], 
                    sorted_indices: List[int], target: Optional[int],
                    found_index: Optional[int], search_range: List[int]):
        """Render data as bar chart."""
        if not data:
            return
            
        n = len(data)
        max_val = max(data) if data else 1
        bar_width = self.visualization_width // n
        bar_width = max(2, min(bar_width, 20))  # Limit bar width
        
        start_x = self.margin_x + (self.visualization_width - n * bar_width) // 2
        
        for i, value in enumerate(data):
            # Calculate bar height
            bar_height = int((value / max_val) * self.visualization_height * 0.8)
            bar_height = max(2, bar_height)
            
            # Calculate position
            x = start_x + i * bar_width
            y = self.margin_y + self.visualization_height - bar_height
            
            # Determine color
            color = self._get_element_color(i, current_indices, sorted_indices, 
                                          target, found_index, search_range, value)
            
            # Draw bar
            bar_rect = pygame.Rect(x, y, bar_width - 1, bar_height)
            pygame.draw.rect(self.screen, color, bar_rect)
            
            # Draw value on top of bar if space allows
            if bar_width > 15 and bar_height > 20:
                value_text = self.small_font.render(str(value), True, THEMES[self.current_theme]['text'])
                text_rect = value_text.get_rect(center=(x + bar_width // 2, y - 10))
                self.screen.blit(value_text, text_rect)
                
    def _render_dots(self, data: List[int], current_indices: List[int],
                    sorted_indices: List[int], target: Optional[int],
                    found_index: Optional[int], search_range: List[int]):
        """Render data as scatter plot."""
        if not data:
            return
            
        n = len(data)
        max_val = max(data) if data else 1
        
        # Calculate positions
        x_spacing = self.visualization_width // n
        start_x = self.margin_x + x_spacing // 2
        
        for i, value in enumerate(data):
            # Calculate position
            x = start_x + i * x_spacing
            y = self.margin_y + self.visualization_height - int((value / max_val) * self.visualization_height * 0.8)
            
            # Determine color and size
            color = self._get_element_color(i, current_indices, sorted_indices,
                                          target, found_index, search_range, value)
            radius = 8 if i in current_indices else 5
            
            # Draw dot
            pygame.draw.circle(self.screen, color, (x, y), radius)
            
            # Draw value label
            if x_spacing > 20:
                value_text = self.small_font.render(str(value), True, THEMES[self.current_theme]['text'])
                text_rect = value_text.get_rect(center=(x, y - 15))
                self.screen.blit(value_text, text_rect)
                
    def _render_circular(self, data: List[int], current_indices: List[int],
                        sorted_indices: List[int], target: Optional[int],
                        found_index: Optional[int], search_range: List[int]):
        """Render data in circular arrangement."""
        if not data:
            return
            
        n = len(data)
        max_val = max(data) if data else 1
        
        # Calculate circle parameters
        center_x = self.margin_x + self.visualization_width // 2
        center_y = self.margin_y + self.visualization_height // 2
        radius = min(self.visualization_width, self.visualization_height) // 3
        
        for i, value in enumerate(data):
            # Calculate angle
            angle = (2 * math.pi * i) / n
            
            # Calculate position
            x = center_x + int(radius * math.cos(angle))
            y = center_y + int(radius * math.sin(angle))
            
            # Determine color and size
            color = self._get_element_color(i, current_indices, sorted_indices,
                                          target, found_index, search_range, value)
            dot_radius = 8 if i in current_indices else 5
            
            # Draw connection line to center
            if i in current_indices:
                pygame.draw.line(self.screen, color, (center_x, center_y), (x, y), 2)
            
            # Draw dot
            pygame.draw.circle(self.screen, color, (x, y), dot_radius)
            
            # Draw value label
            value_text = self.small_font.render(str(value), True, THEMES[self.current_theme]['text'])
            text_rect = value_text.get_rect(center=(x, y - 15))
            self.screen.blit(value_text, text_rect)
            
    def _get_element_color(self, index: int, current_indices: List[int],
                          sorted_indices: List[int], target: Optional[int],
                          found_index: Optional[int], search_range: List[int],
                          value: int) -> Tuple[int, int, int]:
        """Determine the color for an element based on its state."""
        theme = THEMES[self.current_theme]
        
        # Found element (for search algorithms)
        if found_index is not None and index == found_index:
            return theme['sorted']
            
        # Currently being processed
        if index in current_indices:
            return theme['comparing']
            
        # Already sorted
        if index in sorted_indices:
            return theme['sorted']
            
        # In search range (for binary search, etc.)
        if search_range and len(search_range) == 2 and search_range[0] <= index <= search_range[1]:
            return theme['accent']
            
        # Target value (for search algorithms)
        if target is not None and value == target:
            return theme['highlight']
            
        # Default color
        return theme['primary']
        
    def _render_step_info(self, step: int, comparisons: int, swaps: int,
                         elapsed_time: float, target: Optional[int],
                         found_index: Optional[int]):
        """Render step information and algorithm status."""
        info_y = self.margin_y + self.visualization_height + 20
        
        # Step counter
        step_text = self.font.render(f"Step: {step}", True, THEMES[self.current_theme]['text'])
        self.screen.blit(step_text, (self.margin_x, info_y))
        
        # Target information (for search algorithms)
        if target is not None:
            target_text = self.font.render(f"Target: {target}", True, THEMES[self.current_theme]['text'])
            self.screen.blit(target_text, (self.margin_x + 150, info_y))
            
            if found_index is not None:
                if found_index >= 0:
                    result_text = self.font.render(f"Found at index: {found_index}", True, THEMES[self.current_theme]['sorted'])
                else:
                    result_text = self.font.render("Not found", True, THEMES[self.current_theme]['secondary'])
                self.screen.blit(result_text, (self.margin_x + 300, info_y))
        
        # Performance metrics
        metrics_y = info_y + 30
        metrics = [
            f"Comparisons: {comparisons}",
            f"Swaps: {swaps}",
            f"Time: {elapsed_time:.2f}s"
        ]
        
        for i, metric in enumerate(metrics):
            metric_text = self.small_font.render(metric, True, THEMES[self.current_theme]['text'])
            self.screen.blit(metric_text, (self.margin_x + i * 150, metrics_y))
            
    def render_legend(self):
        """Render color legend for the visualization."""
        legend_x = WINDOW_WIDTH - 200
        legend_y = 50
        legend_width = 180
        legend_height = 120
        
        # Legend background
        legend_rect = pygame.Rect(legend_x, legend_y, legend_width, legend_height)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['panel'], legend_rect)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['border'], legend_rect, 2)
        
        # Legend title
        title_text = self.small_font.render("Legend", True, THEMES[self.current_theme]['text'])
        self.screen.blit(title_text, (legend_x + 10, legend_y + 10))
        
        # Legend items
        theme = THEMES[self.current_theme]
        legend_items = [
            ("Normal", theme['primary']),
            ("Comparing", theme['comparing']),
            ("Sorted", theme['sorted']),
            ("Target", theme['highlight'])
        ]
        
        for i, (label, color) in enumerate(legend_items):
            y_pos = legend_y + 35 + i * 20
            
            # Color indicator
            color_rect = pygame.Rect(legend_x + 10, y_pos, 15, 15)
            pygame.draw.rect(self.screen, color, color_rect)
            
            # Label
            label_text = self.small_font.render(label, True, THEMES[self.current_theme]['text'])
            self.screen.blit(label_text, (legend_x + 30, y_pos + 2))
            
    def render_algorithm_complexity(self, algorithm_name: str):
        """Render algorithm complexity information."""
        if algorithm_name not in ALGORITHM_INFO:
            return
            
        info = ALGORITHM_INFO[algorithm_name]
        complexity_x = 50
        complexity_y = WINDOW_HEIGHT - 100
        
        # Complexity background
        complexity_rect = pygame.Rect(complexity_x - 10, complexity_y - 10, 500, 80)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['panel'], complexity_rect)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['border'], complexity_rect, 2)
        
        # Algorithm name
        name_text = self.font.render(algorithm_name, True, THEMES[self.current_theme]['text'])
        self.screen.blit(name_text, (complexity_x, complexity_y))
        
        # Complexity information
        time_text = self.small_font.render(f"Time: {info['time_complexity']}", True, THEMES[self.current_theme]['text'])
        space_text = self.small_font.render(f"Space: {info['space_complexity']}", True, THEMES[self.current_theme]['text'])
        
        self.screen.blit(time_text, (complexity_x, complexity_y + 25))
        self.screen.blit(space_text, (complexity_x + 150, complexity_y + 25))
        
        # Description
        desc_text = self.small_font.render(info['description'], True, THEMES[self.current_theme]['text'])
        self.screen.blit(desc_text, (complexity_x, complexity_y + 45))
        
    def render_progress_bar(self, progress: float):
        """Render a progress bar for algorithm completion."""
        bar_x = self.margin_x
        bar_y = self.margin_y - 30
        bar_width = self.visualization_width
        bar_height = 20
        
        # Background
        bg_rect = pygame.Rect(bar_x, bar_y, bar_width, bar_height)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['panel'], bg_rect)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['border'], bg_rect, 2)
        
        # Progress
        progress_width = int(bar_width * progress)
        progress_rect = pygame.Rect(bar_x, bar_y, progress_width, bar_height)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['primary'], progress_rect)
        
        # Progress text
        progress_text = self.small_font.render(f"{progress * 100:.1f}%", True, THEMES[self.current_theme]['text'])
        text_rect = progress_text.get_rect(center=(bar_x + bar_width // 2, bar_y + bar_height // 2))
        self.screen.blit(progress_text, text_rect)
