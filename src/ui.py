"""Simple UI components for robot interface."""

import pygame


class Button:
    """Simple button component."""
    
    def __init__(self, x, y, width, height, text, color=(70, 130, 180), hover_color=(100, 160, 210)):
        """Initialize button."""
        self.rect = pygame.Rect(x, y, width, height)
        self.text = text
        self.color = color
        self.hover_color = hover_color
        self.normal_color = color
        self.is_hovered = False
        self.is_pressed = False
        
    def handle_event(self, event):
        """Handle mouse events."""
        if event.type == pygame.MOUSEMOTION:
            self.is_hovered = self.rect.collidepoint(event.pos)
            
        elif event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1 and self.rect.collidepoint(event.pos):
                self.is_pressed = True
                return True
                
        elif event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1 and self.is_pressed:
                self.is_pressed = False
                if self.rect.collidepoint(event.pos):
                    return "clicked"
                    
        return False
    
    def draw(self, screen, font):
        """Draw button."""
        # Choose color based on state
        if self.is_pressed:
            color = tuple(max(0, c - 40) for c in self.color)  # Darker when pressed
        elif self.is_hovered:
            color = self.hover_color
        else:
            color = self.color
            
        # Draw button rectangle
        pygame.draw.rect(screen, color, self.rect, border_radius=10)
        pygame.draw.rect(screen, (255, 255, 255), self.rect, width=3, border_radius=10)
        
        # Draw text
        text_surface = font.render(self.text, True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=self.rect.center)
        screen.blit(text_surface, text_rect)


class StatusDisplay:
    """Display status messages."""
    
    def __init__(self, x, y, width, height):
        """Initialize status display."""
        self.rect = pygame.Rect(x, y, width, height)
        self.messages = []
        self.max_messages = 8
        
    def add_message(self, message):
        """Add a status message."""
        self.messages.append(message)
        if len(self.messages) > self.max_messages:
            self.messages.pop(0)
    
    def draw(self, screen, font):
        """Draw status messages."""
        y_offset = self.rect.y + 10
        for message in self.messages[-self.max_messages:]:
            text_surface = font.render(message, True, (255, 255, 255))
            screen.blit(text_surface, (self.rect.x + 10, y_offset))
            y_offset += 25
