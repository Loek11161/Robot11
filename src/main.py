"""
Main Robot Interface - Phase 1: Speech Only
Listen → Transcribe → Think → Speak
"""

import time
import pygame
from src.speech import SpeechRecognizer, SpeechSynthesizer
from src.chat import RobotChatBot
from src.config import ROBOT_NAME


class RobotInterface:
    """Main robot interface controller."""
    
    def __init__(self):
        """Initialize robot interface."""
        print(f"🤖 Initializing {ROBOT_NAME}...")
        
        # Initialize components
        self.recognizer = SpeechRecognizer()
        self.synthesizer = SpeechSynthesizer()
        self.chatbot = RobotChatBot()
        
        # Initialize pygame for keyboard input
        pygame.init()
        self.screen = pygame.display.set_mode((400, 200))
        pygame.display.set_caption(f"{ROBOT_NAME} - Press SPACE to talk, ESC to quit")
        
        self.running = True
        
        print(f"✅ {ROBOT_NAME} is ready!")
        print("\n🎤 Press and hold SPACE to record, release to process")
        print("🚪 Press ESC to quit\n")
        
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
                    elif event.key == pygame.K_SPACE:
                        # Start recording
                        self.recognizer.start_recording()
                        
                elif event.type == pygame.KEYUP:
                    if event.key == pygame.K_SPACE:
                        # Stop recording and process
                        self.process_speech()
            
            # If recording, continuously capture audio
            if self.recognizer.is_recording:
                self.recognizer.record_audio_chunk(0.1)
            
            # Update display
            self.screen.fill((30, 30, 30))
            clock.tick(30)  # 30 FPS
        
        self.cleanup()
    
    def process_speech(self):
        """Process recorded speech: transcribe → think → speak."""
        print("\n" + "="*50)
        
        # 1. Transcribe speech to text
        user_text = self.recognizer.stop_recording()
        
        if not user_text:
            print("⚠️  No speech detected")
            return
        
        # 2. Think (generate response)
        response_text = self.chatbot.chat(user_text)
        
        if not response_text:
            print("⚠️  No response generated")
            return
        
        # 3. Speak response
        self.synthesizer.speak(response_text)
        
        print("="*50 + "\n")
        print("🎤 Ready for next input (press SPACE)")
    
    def cleanup(self):
        """Clean up resources."""
        print(f"\n👋 Shutting down {ROBOT_NAME}...")
        pygame.quit()
        print("✅ Goodbye!")


def main():
    """Entry point."""
    try:
        robot = RobotInterface()
        robot.run()
    except KeyboardInterrupt:
        print("\n\n⚠️  Interrupted by user")
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
