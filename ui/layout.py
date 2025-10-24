"""
UI Layout management for AlgoVision Algorithm Visualizer.
Handles positioning and organization of UI components.
"""

import pygame
from typing import List, Dict, Any, Tuple, Optional
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import *
from ui.components import *

class UILayout:
    """Manages the layout and positioning of UI components."""
    
    def __init__(self):
        """Initialize the UI layout manager."""
        self.components = {}
        self.panels = {}
        self.current_theme = "dark"
        
        # Layout constants
        self.panel_padding = 10
        self.component_spacing = 10
        self.section_spacing = 20
        
        # Panel definitions
        self._setup_panels()
        
    def _setup_panels(self):
        """Set up UI panels and their positions."""
        # Control panel (top left)
        self.panels['control'] = {
            'rect': pygame.Rect(10, 10, 300, 200),
            'title': 'Controls',
            'components': []
        }
        
        # Settings panel (top right)
        self.panels['settings'] = {
            'rect': pygame.Rect(WINDOW_WIDTH - 310, 10, 300, 200),
            'title': 'Settings',
            'components': []
        }
        
        # Statistics panel (bottom right)
        self.panels['statistics'] = {
            'rect': pygame.Rect(WINDOW_WIDTH - 310, 220, 300, 150),
            'title': 'Statistics',
            'components': []
        }
        
        # Algorithm info panel (bottom left)
        self.panels['algorithm_info'] = {
            'rect': pygame.Rect(10, 220, 300, 150),
            'title': 'Algorithm Information',
            'components': []
        }
        
        # Visualization area (center)
        self.panels['visualization'] = {
            'rect': pygame.Rect(320, 10, WINDOW_WIDTH - 330, WINDOW_HEIGHT - 20),
            'title': 'Visualization',
            'components': []
        }
        
    def add_component(self, name: str, component: UIComponent, panel: str = 'control'):
        """
        Add a component to a specific panel.
        
        Args:
            name: Component name
            component: UI component instance
            panel: Panel to add component to
        """
        if panel in self.panels:
            self.components[name] = component
            self.panels[panel]['components'].append(name)
            
    def remove_component(self, name: str):
        """Remove a component from the layout."""
        if name in self.components:
            del self.components[name]
            # Remove from all panels
            for panel in self.panels.values():
                if name in panel['components']:
                    panel['components'].remove(name)
                    
    def get_component(self, name: str) -> Optional[UIComponent]:
        """Get a component by name."""
        return self.components.get(name)
        
    def update_layout(self, window_width: int, window_height: int):
        """
        Update layout when window size changes.
        
        Args:
            window_width: New window width
            window_height: New window height
        """
        # Update panel positions and sizes
        self.panels['settings']['rect'].x = window_width - 310
        self.panels['statistics']['rect'].x = window_width - 310
        self.panels['statistics']['rect'].y = window_height - 160
        self.panels['algorithm_info']['rect'].y = window_height - 160
        self.panels['visualization']['rect'].width = window_width - 330
        self.panels['visualization']['rect'].height = window_height - 20
        
        # Reposition components if needed
        self._reposition_components()
        
    def _reposition_components(self):
        """Reposition components within their panels."""
        for panel_name, panel in self.panels.items():
            if not panel['components']:
                continue
                
            # Calculate component positions
            x = panel['rect'].x + self.panel_padding
            y = panel['rect'].y + 30  # Leave space for title
            
            for component_name in panel['components']:
                component = self.components.get(component_name)
                if component:
                    component.rect.x = x
                    component.rect.y = y
                    y += component.rect.height + self.component_spacing
                    
    def render_panels(self, screen: pygame.Surface):
        """Render all panels and their components."""
        for panel_name, panel in self.panels.items():
            self._render_panel(screen, panel)
            
        # Render components
        for component in self.components.values():
            component.render(screen)
            
    def _render_panel(self, screen: pygame.Surface, panel: Dict[str, Any]):
        """Render a single panel."""
        # Panel background
        pygame.draw.rect(screen, THEMES[self.current_theme]['panel'], panel['rect'])
        pygame.draw.rect(screen, THEMES[self.current_theme]['border'], panel['rect'], 2)
        
        # Panel title
        font = pygame.font.Font(None, 24)
        title_text = font.render(panel['title'], True, THEMES[self.current_theme]['text'])
        title_rect = title_text.get_rect()
        title_rect.x = panel['rect'].x + self.panel_padding
        title_rect.y = panel['rect'].y + 5
        screen.blit(title_text, title_rect)
        
    def handle_events(self, events: List[pygame.event.Event]) -> Dict[str, bool]:
        """
        Handle events for all components.
        
        Args:
            events: List of pygame events
            
        Returns:
            Dictionary of event handling results
        """
        results = {}
        
        for event in events:
            for name, component in self.components.items():
                if component.handle_event(event):
                    results[name] = True
                    
        return results
        
    def set_theme(self, theme: str):
        """Set the current theme for the layout."""
        if theme in THEMES:
            self.current_theme = theme
            
    def get_panel_rect(self, panel_name: str) -> Optional[pygame.Rect]:
        """Get the rectangle of a specific panel."""
        panel = self.panels.get(panel_name)
        return panel['rect'] if panel else None
        
    def arrange_components_vertically(self, panel_name: str, start_y: int = None):
        """
        Arrange components in a panel vertically.
        
        Args:
            panel_name: Name of the panel
            start_y: Starting Y position (optional)
        """
        panel = self.panels.get(panel_name)
        if not panel:
            return
            
        y = start_y if start_y is not None else panel['rect'].y + 30
        
        for component_name in panel['components']:
            component = self.components.get(component_name)
            if component:
                component.rect.x = panel['rect'].x + self.panel_padding
                component.rect.y = y
                y += component.rect.height + self.component_spacing
                
    def arrange_components_horizontally(self, panel_name: str, start_x: int = None, start_y: int = None):
        """
        Arrange components in a panel horizontally.
        
        Args:
            panel_name: Name of the panel
            start_x: Starting X position (optional)
            start_y: Starting Y position (optional)
        """
        panel = self.panels.get(panel_name)
        if not panel:
            return
            
        x = start_x if start_x is not None else panel['rect'].x + self.panel_padding
        y = start_y if start_y is not None else panel['rect'].y + 30
        
        for component_name in panel['components']:
            component = self.components.get(component_name)
            if component:
                component.rect.x = x
                component.rect.y = y
                x += component.rect.width + self.component_spacing
                
    def create_control_panel(self) -> Dict[str, UIComponent]:
        """
        Create a standard control panel with common controls.
        
        Returns:
            Dictionary of created components
        """
        components = {}
        
        # Control buttons
        button_width = 80
        button_height = 30
        button_spacing = 10
        
        start_x = self.panels['control']['rect'].x + self.panel_padding
        start_y = self.panels['control']['rect'].y + 30
        
        # Start button
        components['start'] = Button(
            "Start", (start_x, start_y), (button_width, button_height),
            lambda: print("Start clicked")
        )
        
        # Pause button
        components['pause'] = Button(
            "Pause", (start_x + button_width + button_spacing, start_y), 
            (button_width, button_height),
            lambda: print("Pause clicked")
        )
        
        # Reset button
        components['reset'] = Button(
            "Reset", (start_x, start_y + button_height + button_spacing), 
            (button_width, button_height),
            lambda: print("Reset clicked")
        )
        
        # Randomize button
        components['randomize'] = Button(
            "Randomize", (start_x + button_width + button_spacing, start_y + button_height + button_spacing), 
            (button_width, button_height),
            lambda: print("Randomize clicked")
        )
        
        return components
        
    def create_settings_panel(self) -> Dict[str, UIComponent]:
        """
        Create a standard settings panel.
        
        Returns:
            Dictionary of created components
        """
        components = {}
        
        panel = self.panels['settings']
        start_x = panel['rect'].x + self.panel_padding
        start_y = panel['rect'].y + 30
        
        # Algorithm dropdown
        components['algorithm'] = Dropdown(
            "Algorithm", (start_x, start_y), (200, 25),
            ["Bubble Sort", "Selection Sort", "Insertion Sort", "Merge Sort", "Quick Sort", "Heap Sort"],
            lambda x: print(f"Algorithm selected: {x}")
        )
        
        # Speed slider
        components['speed'] = Slider(
            "Speed", (start_x, start_y + 40), (200, 20),
            1, 10, 5, lambda x: print(f"Speed: {x}")
        )
        
        # Data size slider
        components['data_size'] = Slider(
            "Data Size", (start_x, start_y + 80), (200, 20),
            10, 100, 50, lambda x: print(f"Data size: {x}")
        )
        
        # Theme dropdown
        components['theme'] = Dropdown(
            "Theme", (start_x, start_y + 120), (200, 25),
            list(THEMES.keys()),
            lambda x: print(f"Theme selected: {x}")
        )
        
        return components
        
    def create_statistics_panel(self) -> Dict[str, UIComponent]:
        """
        Create a statistics display panel.
        
        Returns:
            Dictionary of created components
        """
        components = {}
        
        panel = self.panels['statistics']
        start_x = panel['rect'].x + self.panel_padding
        start_y = panel['rect'].y + 30
        
        # Statistics labels (these would be updated dynamically)
        font = pygame.font.Font(None, 20)
        
        # Create text surfaces for statistics
        stats = [
            ("Comparisons:", "0"),
            ("Swaps:", "0"),
            ("Time:", "0.00s"),
            ("Steps:", "0")
        ]
        
        for i, (label, value) in enumerate(stats):
            y_pos = start_y + i * 25
            # These would be updated with actual values during rendering
            components[f'stat_{i}'] = {
                'label': label,
                'value': value,
                'position': (start_x, y_pos)
            }
            
        return components
        
    def get_visualization_area(self) -> pygame.Rect:
        """Get the visualization area rectangle."""
        return self.panels['visualization']['rect']
        
    def is_point_in_visualization(self, point: Tuple[int, int]) -> bool:
        """Check if a point is within the visualization area."""
        viz_rect = self.get_visualization_area()
        return viz_rect.collidepoint(point)
        
    def get_component_at_point(self, point: Tuple[int, int]) -> Optional[UIComponent]:
        """
        Get the component at a specific point.
        
        Args:
            point: (x, y) coordinates
            
        Returns:
            Component at the point, or None
        """
        for component in self.components.values():
            if component.rect.collidepoint(point):
                return component
        return None
        
    def update_component_positions(self):
        """Update all component positions based on current layout."""
        for panel_name, panel in self.panels.items():
            if panel_name == 'control':
                self.arrange_components_vertically(panel_name)
            elif panel_name == 'settings':
                self.arrange_components_vertically(panel_name)
            elif panel_name == 'statistics':
                self.arrange_components_vertically(panel_name)
            elif panel_name == 'algorithm_info':
                self.arrange_components_vertically(panel_name)
