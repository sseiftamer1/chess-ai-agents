#!/usr/bin/env python3
"""
LoveChess - A Python Chess Game with AI
Entry point for the application
"""

import pygame
import sys
import os
from chess_game import ChessGame

def main():
    """Main entry point for the LoveChess application"""
    # Initialize pygame
    pygame.init()
    
    # Create assets/sounds directory if it doesn't exist
    os.makedirs('assets/sounds', exist_ok=True)
    
    # Set up the game
    game = ChessGame()
    
    try:
        # Start the game
        game.start_game()
    except Exception as e:
        print(f"Error: {e}")
        import traceback
        traceback.print_exc()
    finally:
        # Clean up pygame
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()
