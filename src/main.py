"""
Main Robot Interface - Phase 1: Speech with GUI
Listen → Transcribe → Think → Speak
"""

import sys
import os
from pathlib import Path

# Add current directory to path
CURRENT_DIR = Path(__file__).parent
sys.path.insert(0, str(CURRENT_DIR))

import time
import pygame
from speech import SpeechRecognizer, SpeechSynthesizer
from chat import RobotChatBot
from config import ROBOT_NAME
from ui import Button, StatusDisplay


class RobotInterface:
    """Main robot interface controller with GUI."""
    
    def __init__(self):
        """Initialize robot interface."""
        print(f"[ROBOT] Initializing {ROBOT_NAME}...")
        
        # Initialize components
        self.recognizer = SpeechRecognizer()
        self.synthesizer = SpeechSynthesizer()
        self.chatbot = RobotChatBot()
        
        # Initialize pygame
        pygame.init()
        
        # Screen setup - fullscreen on touchscreen
        self.screen_width = 1280
        self.screen_height = 800
        self.screen = pygame.display.set_mode((self.screen_width, self.screen_height))
        pygame.display.set_caption(f"{ROBOT_NAME}")
        
        # Fonts
        self.title_font = pygame.font.Font(None, 72)
        self.button_font = pygame.font.Font(None, 48)
        self.status_font = pygame.font.Font(None, 24)
        
        # Colors
        self.bg_color = (20, 20, 30)
        self.title_color = (100, 180, 255)
        
        # Create UI elements
        button_width = 400
        button_height = 150
        button_x = (self.screen_width - button_width) // 2
        button_y = 250
        
        self.listen_button = Button(
            button_x, button_y, button_width, button_height,
            "LUISTER",
            color=(50, 150, 50),
            hover_color=(80, 180, 80)
        )
        
        # Status display at bottom
        self.status_display = StatusDisplay(
            20, 450, self.screen_width - 40, 330
        )
        
        self.running = True
        self.is_listening = False
        
        print(f"[OK] {ROBOT_NAME} is ready!")
        self.status_display.add_message("[OK] Galaxy Bot is klaar!")
        self.status_display.add_message("[INFO] Klik op LUISTER knop om te praten")
        
    def run(self):
        """Main application loop."""
        clock = pygame.time.Clock()
        
        while self.running:
            # Handle events
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    self.running = False
                    
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        self.running = False
                
                # Handle button events
                result = self.listen_button.handle_event(event)
                
                if result == "clicked":
                    if not self.is_listening:
                        # Start listening
                        self.start_listening()
                    else:
                        # Stop listening and process
                        self.stop_and_process()
            
            # If listening, continuously capture audio
            if self.is_listening:
                self.recognizer.record_audio_chunk(0.1)
                # Update button text
                self.listen_button.text = "STOP"
                self.listen_button.color = (200, 50, 50)
                self.listen_button.hover_color = (230, 80, 80)
            else:
                self.listen_button.text = "LUISTER"
                self.listen_button.color = (50, 150, 50)
                self.listen_button.hover_color = (80, 180, 80)
            
            # Draw everything
            self.draw()
            
            clock.tick(30)  # 30 FPS
        
        self.cleanup()
    
    def start_listening(self):
        """Start recording audio."""
        self.is_listening = True
        self.recognizer.start_recording()
        self.status_display.add_message("[MIC] Luisteren...")
    
    def stop_and_process(self):
        """Stop recording and process speech."""
        self.is_listening = False
        self.status_display.add_message("[PROCESSING] Verwerken...")
        pygame.display.flip()  # Update screen immediately
        
        # Process in next frame to keep UI responsive
        self.process_speech()
    
    def process_speech(self):
        """Process recorded speech: transcribe → think → speak."""
        # 1. Transcribe speech to text
        user_text = self.recognizer.stop_recording()
        
        if not user_text:
            self.status_display.add_message("[WARN] Geen spraak gedetecteerd")
            return
        
        self.status_display.add_message(f"[JIJ] {user_text}")
        
        # 2. Think (generate response)
        response_text = self.chatbot.chat(user_text)
        
        if not response_text:
            self.status_display.add_message("[WARN] Geen antwoord gegenereerd")
            return
        
        self.status_display.add_message(f"[ROBOT] {response_text}")
        
        # 3. Speak response
        self.synthesizer.speak(response_text)
        
        self.status_display.add_message("[OK] Klaar voor volgende vraag")
    
    def draw(self):
        """Draw the UI."""
        # Clear screen
        self.screen.fill(self.bg_color)
        
        # Draw title
        title_text = self.title_font.render(ROBOT_NAME, True, self.title_color)
        title_rect = title_text.get_rect(center=(self.screen_width // 2, 100))
        self.screen.blit(title_text, title_rect)
        
        # Draw button
        self.listen_button.draw(self.screen, self.button_font)
        
        # Draw status display
        self.status_display.draw(self.screen, self.status_font)
        
        # Update display
        pygame.display.flip()
    
    def cleanup(self):
        """Clean up resources."""
        print(f"\n[SHUTDOWN] Shutting down {ROBOT_NAME}...")
        pygame.quit()
        print("[OK] Goodbye!")



def main():
    """Entry point."""
    try:
        robot = RobotInterface()
        robot.run()
    except KeyboardInterrupt:
        print("\n\n[INTERRUPT] Interrupted by user")
    except Exception as e:
        print(f"\n[ERROR] {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
