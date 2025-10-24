"""
UI Components for AlgoVision Algorithm Visualizer.
Implements buttons, sliders, dropdowns, and other interactive elements.
"""

import pygame
from typing import Callable, List, Dict, Any, Optional, Tuple
import sys
import os

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import *

class UIComponent:
    """Base class for all UI components."""
    
    def __init__(self, x: int, y: int, width: int, height: int):
        """
        Initialize UI component.
        
        Args:
            x: X position
            y: Y position
            width: Component width
            height: Component height
        """
        self.rect = pygame.Rect(x, y, width, height)
        self.visible = True
        self.enabled = True
        self.hovered = False
        self.pressed = False
        
    def handle_event(self, event: pygame.event.Event) -> bool:
        """
        Handle pygame events.
        
        Args:
            event: Pygame event
            
        Returns:
            True if event was handled, False otherwise
        """
        if not self.visible or not self.enabled:
            return False
            
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
            return self.hovered
            
        return False
        
    def render(self, screen: pygame.Surface):
        """Render the component."""
        if not self.visible:
            return

class Button(UIComponent):
    """Interactive button component."""
    
    def __init__(self, text: str, pos: Tuple[int, int], size: Tuple[int, int],
                 callback: Callable[[], None], color: Tuple[int, int, int] = None):
        """
        Initialize button.
        
        Args:
            text: Button text
            pos: Position (x, y)
            size: Size (width, height)
            callback: Function to call when clicked
            color: Button color
        """
        super().__init__(pos[0], pos[1], size[0], size[1])
        self.text = text
        self.callback = callback
        self.color = color or THEMES["dark"]["primary"]
        self.text_color = WHITE
        self.border_color = THEMES["dark"]["border"]
        self.hover_color = tuple(min(255, c + 30) for c in self.color)
        self.press_color = tuple(max(0, c - 30) for c in self.color)
        
        # Font
        self.font = pygame.font.Font(None, 24)
        
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle button events."""
        # Handle mouse motion for hover detection
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
            return self.hovered
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.pressed = True
                return True
                
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.pressed and self.rect.collidepoint(event.pos):
                self.callback()
                self.pressed = False
                return True
            self.pressed = False
            
        return False
        
    def render(self, screen: pygame.Surface):
        """Render the button."""
        if not self.visible:
            return
            
        # Determine color based on state
        if self.pressed:
            color = self.press_color
        elif self.hovered:
            color = self.hover_color
        else:
            color = self.color
            
        # Draw button
        pygame.draw.rect(screen, color, self.rect)
        pygame.draw.rect(screen, self.border_color, self.rect, 2)
        
        # Draw text
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)

class Slider(UIComponent):
    """Interactive slider component."""
    
    def __init__(self, label: str, pos: Tuple[int, int], size: Tuple[int, int],
                 min_val: float, max_val: float, initial_val: float,
                 callback: Callable[[float], None]):
        """
        Initialize slider.
        
        Args:
            label: Slider label
            pos: Position (x, y)
            size: Size (width, height)
            min_val: Minimum value
            max_val: Maximum value
            initial_val: Initial value
            callback: Function to call when value changes
        """
        super().__init__(pos[0], pos[1], size[0], size[1])
        self.label = label
        self.min_val = min_val
        self.max_val = max_val
        self.value = initial_val
        self.callback = callback
        self.dragging = False
        
        # Colors
        self.track_color = THEMES["dark"]["panel"]
        self.fill_color = THEMES["dark"]["primary"]
        self.handle_color = THEMES["dark"]["accent"]
        self.border_color = THEMES["dark"]["border"]
        self.text_color = THEMES["dark"]["text"]
        
        # Font
        self.font = pygame.font.Font(None, 20)
        
        # Handle size
        self.handle_size = 20
        
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle slider events."""
        # Handle mouse motion for hover detection
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
            if self.dragging:
                self._update_value(event.pos[0])
                return True
            return self.hovered
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.dragging = True
                self._update_value(event.pos[0])
                return True
                
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self.dragging = False
            
        return False
        
    def _update_value(self, mouse_x: int):
        """Update slider value based on mouse position."""
        # Calculate relative position
        rel_x = mouse_x - self.rect.x
        rel_x = max(0, min(self.rect.width, rel_x))
        
        # Convert to value
        ratio = rel_x / self.rect.width
        new_value = self.min_val + ratio * (self.max_val - self.min_val)
        
        # Round to integer if both min and max are integers
        if isinstance(self.min_val, int) and isinstance(self.max_val, int):
            new_value = int(round(new_value))
            
        if new_value != self.value:
            self.value = new_value
            self.callback(self.value)
            
    def render(self, screen: pygame.Surface):
        """Render the slider."""
        if not self.visible:
            return
            
        # Draw label
        label_text = self.font.render(f"{self.label}: {self.value}", True, self.text_color)
        screen.blit(label_text, (self.rect.x, self.rect.y - 25))
        
        # Draw track
        track_rect = pygame.Rect(self.rect.x, self.rect.y + self.rect.height // 2 - 2,
                                self.rect.width, 4)
        pygame.draw.rect(screen, self.track_color, track_rect)
        pygame.draw.rect(screen, self.border_color, track_rect, 1)
        
        # Draw fill
        fill_width = int((self.value - self.min_val) / (self.max_val - self.min_val) * self.rect.width)
        fill_rect = pygame.Rect(self.rect.x, self.rect.y + self.rect.height // 2 - 2,
                               fill_width, 4)
        pygame.draw.rect(screen, self.fill_color, fill_rect)
        
        # Draw handle
        handle_x = self.rect.x + fill_width - self.handle_size // 2
        handle_y = self.rect.y + self.rect.height // 2 - self.handle_size // 2
        handle_rect = pygame.Rect(handle_x, handle_y, self.handle_size, self.handle_size)
        
        handle_color = self.handle_color
        if self.dragging or self.hovered:
            handle_color = tuple(min(255, c + 30) for c in handle_color)
            
        pygame.draw.circle(screen, handle_color, handle_rect.center, self.handle_size // 2)
        pygame.draw.circle(screen, self.border_color, handle_rect.center, self.handle_size // 2, 2)

class Dropdown(UIComponent):
    """Interactive dropdown component."""
    
    def __init__(self, label: str, pos: Tuple[int, int], size: Tuple[int, int],
                 options: List[str], callback: Callable[[str], None]):
        """
        Initialize dropdown.
        
        Args:
            label: Dropdown label
            pos: Position (x, y)
            size: Size (width, height)
            options: List of options
            callback: Function to call when option is selected
        """
        super().__init__(pos[0], pos[1], size[0], size[1])
        self.label = label
        self.options = options
        self.callback = callback
        self.selected_option = options[0] if options else ""
        self.expanded = False
        self.hovered_option = -1
        
        # Colors
        self.bg_color = THEMES["dark"]["panel"]
        self.border_color = THEMES["dark"]["border"]
        self.text_color = THEMES["dark"]["text"]
        self.hover_color = THEMES["dark"]["primary"]
        self.selected_color = THEMES["dark"]["accent"]
        
        # Font
        self.font = pygame.font.Font(None, 20)
        
        # Calculate expanded height
        self.expanded_height = len(options) * (self.rect.height + 2)
        
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle dropdown events."""
        # Handle mouse motion for hover detection
        if event.type == pygame.MOUSEMOTION:
            self.hovered = self.rect.collidepoint(event.pos)
            if self.expanded:
                # Check hover over options
                self.hovered_option = -1
                for i, option in enumerate(self.options):
                    option_rect = pygame.Rect(
                        self.rect.x,
                        self.rect.y + self.rect.height + 2 + i * (self.rect.height + 2),
                        self.rect.width,
                        self.rect.height
                    )
                    if option_rect.collidepoint(event.pos):
                        self.hovered_option = i
                        break
            return self.hovered or self.expanded
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.expanded = not self.expanded
                return True
            elif self.expanded:
                # Check if clicking on an option
                for i, option in enumerate(self.options):
                    option_rect = pygame.Rect(
                        self.rect.x, 
                        self.rect.y + self.rect.height + 2 + i * (self.rect.height + 2),
                        self.rect.width, 
                        self.rect.height
                    )
                    if option_rect.collidepoint(event.pos):
                        self.selected_option = option
                        self.callback(option)
                        self.expanded = False
                        return True
                # Clicked outside, close dropdown
                self.expanded = False
                
        return False
        
    def render(self, screen: pygame.Surface):
        """Render the dropdown."""
        if not self.visible:
            return
            
        # Draw label
        label_text = self.font.render(self.label, True, self.text_color)
        screen.blit(label_text, (self.rect.x, self.rect.y - 25))
        
        # Draw main dropdown
        pygame.draw.rect(screen, self.bg_color, self.rect)
        pygame.draw.rect(screen, self.border_color, self.rect, 2)
        
        # Draw selected option text
        selected_text = self.font.render(self.selected_option, True, self.text_color)
        text_rect = selected_text.get_rect(center=self.rect.center)
        screen.blit(selected_text, text_rect)
        
        # Draw dropdown arrow
        arrow_points = [
            (self.rect.right - 15, self.rect.centery - 3),
            (self.rect.right - 10, self.rect.centery + 3),
            (self.rect.right - 5, self.rect.centery - 3)
        ]
        pygame.draw.polygon(screen, self.text_color, arrow_points)
        
        # Draw expanded options
        if self.expanded:
            for i, option in enumerate(self.options):
                option_rect = pygame.Rect(
                    self.rect.x,
                    self.rect.y + self.rect.height + 2 + i * (self.rect.height + 2),
                    self.rect.width,
                    self.rect.height
                )
                
                # Determine color
                if i == self.hovered_option:
                    color = self.hover_color
                elif option == self.selected_option:
                    color = self.selected_color
                else:
                    color = self.bg_color
                    
                pygame.draw.rect(screen, color, option_rect)
                pygame.draw.rect(screen, self.border_color, option_rect, 1)
                
                # Draw option text
                option_text = self.font.render(option, True, self.text_color)
                text_rect = option_text.get_rect(center=option_rect.center)
                screen.blit(option_text, text_rect)

class Checkbox(UIComponent):
    """Interactive checkbox component."""
    
    def __init__(self, label: str, pos: Tuple[int, int], size: int,
                 initial_state: bool, callback: Callable[[bool], None]):
        """
        Initialize checkbox.
        
        Args:
            label: Checkbox label
            pos: Position (x, y)
            size: Checkbox size
            initial_state: Initial checked state
            callback: Function to call when state changes
        """
        super().__init__(pos[0], pos[1], size, size)
        self.label = label
        self.checked = initial_state
        self.callback = callback
        
        # Colors
        self.bg_color = THEMES["dark"]["panel"]
        self.border_color = THEMES["dark"]["border"]
        self.check_color = THEMES["dark"]["accent"]
        self.text_color = THEMES["dark"]["text"]
        
        # Font
        self.font = pygame.font.Font(None, 20)
        
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle checkbox events."""
        if not super().handle_event(event):
            return False
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.checked = not self.checked
                self.callback(self.checked)
                return True
                
        return False
        
    def render(self, screen: pygame.Surface):
        """Render the checkbox."""
        if not self.visible:
            return
            
        # Draw checkbox
        pygame.draw.rect(screen, self.bg_color, self.rect)
        pygame.draw.rect(screen, self.border_color, self.rect, 2)
        
        # Draw checkmark if checked
        if self.checked:
            check_points = [
                (self.rect.x + 3, self.rect.centery),
                (self.rect.centerx, self.rect.bottom - 3),
                (self.rect.right - 3, self.rect.y + 3)
            ]
            pygame.draw.lines(screen, self.check_color, False, check_points, 3)
            
        # Draw label
        label_text = self.font.render(self.label, True, self.text_color)
        screen.blit(label_text, (self.rect.right + 10, self.rect.centery - 10))

class TextBox(UIComponent):
    """Interactive text input component."""
    
    def __init__(self, pos: Tuple[int, int], size: Tuple[int, int],
                 initial_text: str = "", callback: Callable[[str], None] = None):
        """
        Initialize text box.
        
        Args:
            pos: Position (x, y)
            size: Size (width, height)
            initial_text: Initial text content
            callback: Function to call when text changes
        """
        super().__init__(pos[0], pos[1], size[0], size[1])
        self.text = initial_text
        self.callback = callback
        self.focused = False
        self.cursor_pos = len(self.text)
        self.cursor_visible = True
        self.cursor_timer = 0
        
        # Colors
        self.bg_color = THEMES["dark"]["panel"]
        self.border_color = THEMES["dark"]["border"]
        self.focus_color = THEMES["dark"]["primary"]
        self.text_color = THEMES["dark"]["text"]
        
        # Font
        self.font = pygame.font.Font(None, 20)
        
    def handle_event(self, event: pygame.event.Event) -> bool:
        """Handle text box events."""
        if not super().handle_event(event):
            return False
            
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if self.rect.collidepoint(event.pos):
                self.focused = True
                # Calculate cursor position based on click
                self._update_cursor_pos(event.pos[0])
                return True
            else:
                self.focused = False
                
        elif event.type == pygame.KEYDOWN and self.focused:
            if event.key == pygame.K_BACKSPACE:
                if self.cursor_pos > 0:
                    self.text = self.text[:self.cursor_pos-1] + self.text[self.cursor_pos:]
                    self.cursor_pos -= 1
                    if self.callback:
                        self.callback(self.text)
            elif event.key == pygame.K_DELETE:
                if self.cursor_pos < len(self.text):
                    self.text = self.text[:self.cursor_pos] + self.text[self.cursor_pos+1:]
                    if self.callback:
                        self.callback(self.text)
            elif event.key == pygame.K_LEFT:
                self.cursor_pos = max(0, self.cursor_pos - 1)
            elif event.key == pygame.K_RIGHT:
                self.cursor_pos = min(len(self.text), self.cursor_pos + 1)
            elif event.key == pygame.K_HOME:
                self.cursor_pos = 0
            elif event.key == pygame.K_END:
                self.cursor_pos = len(self.text)
            elif event.unicode.isprintable():
                self.text = self.text[:self.cursor_pos] + event.unicode + self.text[self.cursor_pos:]
                self.cursor_pos += 1
                if self.callback:
                    self.callback(self.text)
                    
        return False
        
    def _update_cursor_pos(self, mouse_x: int):
        """Update cursor position based on mouse click."""
        # Simple approximation - could be improved with proper text measurement
        rel_x = mouse_x - self.rect.x
        char_width = 10  # Approximate character width
        self.cursor_pos = min(len(self.text), max(0, rel_x // char_width))
        
    def render(self, screen: pygame.Surface):
        """Render the text box."""
        if not self.visible:
            return
            
        # Determine border color
        border_color = self.focus_color if self.focused else self.border_color
        
        # Draw text box
        pygame.draw.rect(screen, self.bg_color, self.rect)
        pygame.draw.rect(screen, border_color, self.rect, 2)
        
        # Draw text
        text_surface = self.font.render(self.text, True, self.text_color)
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)
        
        # Draw cursor if focused
        if self.focused and self.cursor_visible:
            cursor_x = self.rect.x + 5 + self.cursor_pos * 10  # Approximate
            cursor_rect = pygame.Rect(cursor_x, self.rect.y + 2, 2, self.rect.height - 4)
            pygame.draw.rect(screen, self.text_color, cursor_rect)
            
    def update(self, dt: float):
        """Update cursor blinking."""
        if self.focused:
            self.cursor_timer += dt
            if self.cursor_timer >= 0.5:  # Blink every 0.5 seconds
                self.cursor_visible = not self.cursor_visible
                self.cursor_timer = 0
