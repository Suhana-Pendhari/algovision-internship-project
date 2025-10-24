#!/usr/bin/env python3
"""
AlgoVision - Algorithm Visualizer
A comprehensive desktop application for visualizing sorting and searching algorithms
using Pygame with real-time animations and educational features.
"""

import pygame
import sys
import os
from typing import List, Dict, Any, Optional, Generator, Tuple
import time
import random
import json

# Add project directories to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config import *
from algorithms.sorting import SORTING_ALGORITHMS
from algorithms.searching import SEARCHING_ALGORITHMS
from visualization.renderer import Renderer
from ui.components import *
from ui.layout import UILayout
from utils.performance import PerformanceTracker
from utils.helpers import *

class AlgoVision:
    """Main application class for AlgoVision Algorithm Visualizer."""
    
    def __init__(self):
        """Initialize the AlgoVision application."""
        pygame.init()
        pygame.mixer.init()
        
        # Set up display with resizable window
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.RESIZABLE)
        pygame.display.set_caption("AlgoVision - Algorithm Visualizer")
        self.clock = pygame.time.Clock()
        
        # Window state
        self.window_width = WINDOW_WIDTH
        self.window_height = WINDOW_HEIGHT
        
        # Initialize components
        self.renderer = Renderer(self.screen)
        self.ui_layout = UILayout()
        self.performance_tracker = PerformanceTracker()
        
        # Application state
        self.running = True
        self.paused = False
        self.algorithm_running = False
        self.current_algorithm = None
        self.algorithm_generator = None
        self.data = []
        self.data_size = DEFAULT_DATA_SIZE
        self.speed = DEFAULT_SPEED
        self.current_theme = "dark"
        
        # Algorithm state tracking
        self.comparisons = 0
        self.swaps = 0
        self.start_time = 0
        self.current_step = 0
        self.total_steps = 0
        
        # Algorithm visualization state
        self.current_indices = []
        self.sorted_indices = []
        self.target = None
        self.search_range = []
        self.found_index = None
        
        # UI components
        self.ui_components = {}
        self._setup_ui()
        
        # Initialize data
        self._generate_random_data()
        
        # Load sounds
        self._load_sounds()
        
        # Set up UI components properly
        self._setup_ui_components()
        
        # Debug: Print UI component info
        print(f"Initialized {len(self.ui_components)} UI components")
        for name, component in self.ui_components.items():
            print(f"  - {name}: {type(component).__name__} at {component.rect}")
        
    def _setup_ui(self):
        """Set up all UI components with top navigation bar layout."""
        # Top navigation bar layout (moved down)
        nav_y = 30
        nav_height = 50
        button_width = 80
        button_height = 35
        button_spacing = 10
        dropdown_width = 150
        dropdown_height = 30
        slider_width = 120
        slider_height = 20
        
        # Control buttons in top navigation bar
        start_x = 10
        self.ui_components['start_btn'] = Button(
            "Start", (start_x, nav_y + 5), (button_width, button_height), 
            self._start_algorithm, color=GREEN
        )
        start_x += button_width + button_spacing
        
        self.ui_components['pause_btn'] = Button(
            "Pause", (start_x, nav_y + 5), (button_width, button_height), 
            self._pause_algorithm, color=ORANGE
        )
        start_x += button_width + button_spacing
        
        self.ui_components['reset_btn'] = Button(
            "Reset", (start_x, nav_y + 5), (button_width, button_height), 
            self._reset_algorithm, color=RED
        )
        start_x += button_width + button_spacing
        
        self.ui_components['randomize_btn'] = Button(
            "Randomize", (start_x, nav_y + 5), (button_width + 20, button_height), 
            self._randomize_data, color=BLUE
        )
        start_x += button_width + 20 + button_spacing
        
        # Algorithm selection dropdown in navigation bar
        algorithm_options = list(SORTING_ALGORITHMS.keys()) + list(SEARCHING_ALGORITHMS.keys())
        self.ui_components['algorithm_dropdown'] = Dropdown(
            "Algorithm", (start_x, nav_y + 10), (dropdown_width, dropdown_height),
            algorithm_options,
            self._select_algorithm
        )
        start_x += dropdown_width + button_spacing
        
        # Speed control slider in navigation bar
        self.ui_components['speed_slider'] = Slider(
            "Speed", (start_x, nav_y + 15), (slider_width, slider_height), 
            1, 10, self.speed, self._update_speed
        )
        start_x += slider_width + button_spacing
        
        # Data size selector in navigation bar
        self.ui_components['size_slider'] = Slider(
            "Size", (start_x, nav_y + 15), (slider_width, slider_height), 
            10, 200, self.data_size, self._update_data_size
        )
        start_x += slider_width + button_spacing
        
        # Theme selector in navigation bar
        self.ui_components['theme_dropdown'] = Dropdown(
            "Theme", (start_x, nav_y + 10), (dropdown_width - 20, dropdown_height),
            list(THEMES.keys()),
            self._select_theme
        )
        start_x += dropdown_width - 20 + button_spacing
        
        # Visualization mode selector in navigation bar
        self.ui_components['viz_mode_dropdown'] = Dropdown(
            "Mode", (start_x, nav_y + 10), (dropdown_width - 20, dropdown_height),
            list(VISUALIZATION_MODES.keys()),
            self._select_visualization_mode
        )
        
    def _load_sounds(self):
        """Load sound effects for user interactions."""
        try:
            # Create simple beep sounds using pygame
            self.sounds = {
                'click': self._create_beep_sound(440, 0.1),
                'swap': self._create_beep_sound(880, 0.05),
                'complete': self._create_beep_sound(660, 0.3)
            }
        except:
            self.sounds = {}
    
    def _create_beep_sound(self, frequency: int, duration: float):
        """Create a simple beep sound."""
        try:
            sample_rate = 22050
            frames = int(duration * sample_rate)
            arr = []
            for i in range(frames):
                time_val = float(i) / sample_rate
                wave = 4096 * (1 if (int(time_val * frequency) % 2) else -1)
                arr.append([int(wave), int(wave)])
            sound = pygame.sndarray.make_sound(pygame.array.array('i', arr))
            return sound
        except:
            return None
    
    def _generate_random_data(self):
        """Generate random data for visualization."""
        self.data = [random.randint(1, 100) for _ in range(self.data_size)]
        self.comparisons = 0
        self.swaps = 0
        self.current_step = 0
        self.total_steps = 0
        
    def _start_algorithm(self):
        """Start the selected algorithm."""
        if not self.current_algorithm:
            # Set default algorithm if none selected
            self.current_algorithm = "Bubble Sort"
            print(f"No algorithm selected, using default: {self.current_algorithm}")
            
        self.algorithm_running = True
        self.paused = False
        self.start_time = time.time()
        self.comparisons = 0
        self.swaps = 0
        self.current_step = 0
        
        # Reset visualization state
        self.current_indices = []
        self.sorted_indices = []
        self.target = None
        self.search_range = []
        self.found_index = None
        
        print(f"Starting algorithm: {self.current_algorithm}")
        print(f"Available sorting algorithms: {list(SORTING_ALGORITHMS.keys())}")
        print(f"Available searching algorithms: {list(SEARCHING_ALGORITHMS.keys())}")
        
        # Get algorithm function
        if self.current_algorithm in SORTING_ALGORITHMS:
            print(f"Found algorithm in SORTING_ALGORITHMS: {SORTING_ALGORITHMS[self.current_algorithm]}")
            print(f"Algorithm type: {type(SORTING_ALGORITHMS[self.current_algorithm])}")
            print(f"Data to process: {self.data}")
            try:
                self.algorithm_generator = SORTING_ALGORITHMS[self.current_algorithm](self.data.copy())
                print(f"Created sorting algorithm generator for {self.current_algorithm}")
            except Exception as e:
                print(f"Error creating sorting algorithm generator: {e}")
                import traceback
                traceback.print_exc()
                self.algorithm_running = False
                return
        elif self.current_algorithm in SEARCHING_ALGORITHMS:
            # For searching, we need a target value
            target = random.choice(self.data)
            print(f"Found algorithm in SEARCHING_ALGORITHMS: {SEARCHING_ALGORITHMS[self.current_algorithm]}")
            print(f"Algorithm type: {type(SEARCHING_ALGORITHMS[self.current_algorithm])}")
            print(f"Data to process: {self.data}, Target: {target}")
            try:
                self.algorithm_generator = SEARCHING_ALGORITHMS[self.current_algorithm](self.data.copy(), target)
                print(f"Created searching algorithm generator for {self.current_algorithm} with target {target}")
            except Exception as e:
                print(f"Error creating searching algorithm generator: {e}")
                import traceback
                traceback.print_exc()
                self.algorithm_running = False
                return
        else:
            print(f"ERROR: Algorithm '{self.current_algorithm}' not found!")
            self.algorithm_running = False
            return
        
        self._play_sound('click')
        print("Algorithm started successfully!")
        
    def _pause_algorithm(self):
        """Pause or resume the algorithm."""
        if self.algorithm_running:
            self.paused = not self.paused
            self._play_sound('click')
            
    def _reset_algorithm(self):
        """Reset the algorithm and data."""
        self.algorithm_running = False
        self.paused = False
        self.algorithm_generator = None
        self._generate_random_data()
        self._play_sound('click')
        
    def _randomize_data(self):
        """Generate new random data."""
        self._generate_random_data()
        self._play_sound('click')
        
    def _select_algorithm(self, algorithm: str):
        """Select an algorithm to visualize."""
        self.current_algorithm = algorithm
        self._play_sound('click')
        
    def _update_speed(self, speed: float):
        """Update algorithm speed."""
        self.speed = int(speed)
        
    def _update_data_size(self, size: float):
        """Update data size."""
        self.data_size = int(size)
        self._generate_random_data()
        
    def _select_theme(self, theme: str):
        """Select visualization theme."""
        self.current_theme = theme
        self.renderer.set_theme(theme)
        self._play_sound('click')
        
    def _select_visualization_mode(self, mode: str):
        """Select visualization mode."""
        self.renderer.set_visualization_mode(mode)
        self._play_sound('click')
        
    def _toggle_fullscreen(self):
        """Toggle fullscreen mode."""
        try:
            # Get current display info
            info = pygame.display.Info()
            current_flags = self.screen.get_flags()
            
            if current_flags & pygame.FULLSCREEN:
                # Exit fullscreen
                self.screen = pygame.display.set_mode((self.window_width, self.window_height), pygame.RESIZABLE)
            else:
                # Enter fullscreen
                self.screen = pygame.display.set_mode((info.current_w, info.current_h), pygame.FULLSCREEN)
                self.window_width = info.current_w
                self.window_height = info.current_h
                
            # Update renderer
            self.renderer.update_dimensions(self.window_width, self.window_height)
            self.ui_layout.update_layout(self.window_width, self.window_height)
            self._play_sound('click')
        except Exception as e:
            print(f"Fullscreen toggle failed: {e}")
            
    def _setup_ui_components(self):
        """Set up UI components with proper callbacks."""
        # Update existing components with proper callbacks
        if 'start_btn' in self.ui_components:
            self.ui_components['start_btn'].callback = self._start_algorithm
        if 'pause_btn' in self.ui_components:
            self.ui_components['pause_btn'].callback = self._pause_algorithm
        if 'reset_btn' in self.ui_components:
            self.ui_components['reset_btn'].callback = self._reset_algorithm
        if 'randomize_btn' in self.ui_components:
            self.ui_components['randomize_btn'].callback = self._randomize_data
        if 'algorithm_dropdown' in self.ui_components:
            self.ui_components['algorithm_dropdown'].callback = self._select_algorithm
        if 'speed_slider' in self.ui_components:
            self.ui_components['speed_slider'].callback = self._update_speed
        if 'size_slider' in self.ui_components:
            self.ui_components['size_slider'].callback = self._update_data_size
        if 'theme_dropdown' in self.ui_components:
            self.ui_components['theme_dropdown'].callback = self._select_theme
        if 'viz_mode_dropdown' in self.ui_components:
            self.ui_components['viz_mode_dropdown'].callback = self._select_visualization_mode
        
    def _play_sound(self, sound_name: str):
        """Play a sound effect."""
        if sound_name in self.sounds and self.sounds[sound_name]:
            try:
                self.sounds[sound_name].play()
            except:
                pass
                
    def _handle_events(self):
        """Handle pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            elif event.type == pygame.VIDEORESIZE:
                # Handle window resize
                self.window_width = event.w
                self.window_height = event.h
                self.screen = pygame.display.set_mode((self.window_width, self.window_height), pygame.RESIZABLE)
                # Update renderer and UI layout
                self.renderer.update_dimensions(self.window_width, self.window_height)
                self.ui_layout.update_layout(self.window_width, self.window_height)
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.algorithm_running:
                        self._pause_algorithm()
                    else:
                        self._start_algorithm()
                elif event.key == pygame.K_r:
                    self._reset_algorithm()
                elif event.key == pygame.K_n:
                    self._randomize_data()
                elif event.key == pygame.K_F11:
                    # Toggle fullscreen
                    self._toggle_fullscreen()
                    
            # Handle UI component events
            for name, component in self.ui_components.items():
                if hasattr(component, 'handle_event'):
                    handled = component.handle_event(event)
                    if handled and event.type == pygame.MOUSEBUTTONDOWN:
                        print(f"UI component '{name}' handled click event")
                
    def _update_algorithm(self):
        """Update algorithm execution."""
        if not self.algorithm_running or self.paused or not self.algorithm_generator:
            return
            
        try:
            # Execute algorithm step
            step_data = next(self.algorithm_generator)
            self.current_step += 1
            
            # Update statistics
            if 'comparisons' in step_data:
                self.comparisons = step_data['comparisons']
            if 'swaps' in step_data:
                self.swaps = step_data['swaps']
            if 'data' in step_data:
                self.data = step_data['data']
                
            # Update visualization state
            if 'current_indices' in step_data:
                self.current_indices = step_data['current_indices']
            if 'sorted_indices' in step_data:
                self.sorted_indices = step_data['sorted_indices']
            if 'target' in step_data:
                self.target = step_data['target']
            if 'search_range' in step_data:
                self.search_range = step_data['search_range']
            if 'found_index' in step_data:
                self.found_index = step_data['found_index']
                
            # Check if algorithm is complete
            if step_data.get('complete', False):
                self.algorithm_running = False
                self._play_sound('complete')
                
        except StopIteration:
            self.algorithm_running = False
            self._play_sound('complete')
            
    def _render(self):
        """Render the application."""
        # Clear screen
        self.screen.fill(THEMES[self.current_theme]['background'])
        
        # Render top navigation bar background (moved down)
        nav_rect = pygame.Rect(0, 20, self.window_width, 60)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['panel'], nav_rect)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['border'], nav_rect, 2)
        # Render visualization (adjusted for navigation bar)
        self.renderer.render_data(
            self.data, 
            self.current_step,
            self.comparisons,
            self.swaps,
            time.time() - self.start_time if self.algorithm_running else 0,
            self.current_indices,
            self.sorted_indices,
            self.target,
            self.search_range,
            self.found_index
        )
            
        # Render statistics
        self._render_statistics()
        
        # Render algorithm info
        self._render_algorithm_info()
        
        # Render UI components last so they appear on top of visualization
        for component in self.ui_components.values():
            component.render(self.screen)
        
        # Update display
        pygame.display.flip()
        
    def _render_statistics(self):
        """Render performance statistics."""
        stats_x = self.window_width - 250
        stats_y = 100  # Below navigation bar (moved down)
        
        # Statistics background
        stats_rect = pygame.Rect(stats_x - 10, stats_y - 10, 240, 200)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['panel'], stats_rect)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['border'], stats_rect, 2)
        
        # Statistics text
        font = pygame.font.Font(None, 24)
        stats = [
            f"Comparisons: {self.comparisons}",
            f"Swaps: {self.swaps}",
            f"Steps: {self.current_step}",
            f"Time: {time.time() - self.start_time:.2f}s" if self.algorithm_running else "Time: 0.00s",
            f"Speed: {self.speed}x",
            f"Data Size: {self.data_size}"
        ]
        
        for i, stat in enumerate(stats):
            text = font.render(stat, True, THEMES[self.current_theme]['text'])
            self.screen.blit(text, (stats_x, stats_y + i * 30))
            
    def _render_algorithm_info(self):
        """Render algorithm information."""
        if not self.current_algorithm:
            return
            
        info_x = 50
        info_y = self.window_height - 120  # Adjusted for navigation bar
        
        # Info background
        info_rect = pygame.Rect(info_x - 10, info_y - 10, 400, 140)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['panel'], info_rect)
        pygame.draw.rect(self.screen, THEMES[self.current_theme]['border'], info_rect, 2)
        
        # Algorithm name
        font_large = pygame.font.Font(None, 28)
        font_small = pygame.font.Font(None, 20)
        
        title = font_large.render(f"Algorithm: {self.current_algorithm}", True, THEMES[self.current_theme]['text'])
        self.screen.blit(title, (info_x, info_y))
        
        # Algorithm complexity
        if self.current_algorithm in ALGORITHM_INFO:
            info = ALGORITHM_INFO[self.current_algorithm]
            complexity = font_small.render(f"Time Complexity: {info['time_complexity']}", True, THEMES[self.current_theme]['text'])
            space = font_small.render(f"Space Complexity: {info['space_complexity']}", True, THEMES[self.current_theme]['text'])
            description = font_small.render(info['description'], True, THEMES[self.current_theme]['text'])
            
            self.screen.blit(complexity, (info_x, info_y + 30))
            self.screen.blit(space, (info_x, info_y + 50))
            self.screen.blit(description, (info_x, info_y + 70))
            
    def run(self):
        """Main application loop."""
        while self.running:
            self._handle_events()
            self._update_algorithm()
            self._render()
            
            # Control frame rate based on speed
            if self.algorithm_running and not self.paused:
                self.clock.tick(60 * self.speed)
            else:
                self.clock.tick(60)
                
        pygame.quit()
        sys.exit()

def main():
    """Main entry point."""
    try:
        app = AlgoVision()
        app.run()
    except Exception as e:
        print(f"Error running AlgoVision: {e}")
        pygame.quit()
        sys.exit(1)

if __name__ == "__main__":
    main()
