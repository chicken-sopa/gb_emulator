import pygame
import sys

class GameBoyRenderer:
    def __init__(self):
        # Initialize pygame
        pygame.init()
        
        # Game Boy original screen dimensions (160x144)
        self.GB_WIDTH, self.GB_HEIGHT = 160, 144
        # Scale factor for display
        self.SCALE = 4
        # Display dimensions
        self.WIDTH, self.HEIGHT = self.GB_WIDTH * self.SCALE, self.GB_HEIGHT * self.SCALE
        
        # Create display surface
        self.screen = pygame.display.set_mode((self.WIDTH, self.HEIGHT))
        pygame.display.set_caption("Game Boy Sprite Renderer")
        
        # Create a surface for the Game Boy screen (actual GB resolution)
        self.gb_screen = pygame.Surface((self.GB_WIDTH, self.GB_HEIGHT))
        
        # Game Boy palette (four shades of green)
        self.colors = [
            (155, 188, 15),  # Lightest green
            (139, 172, 15),  # Light green
            (48, 98, 48),    # Dark green
            (15, 56, 15)     # Darkest green
        ]
        
        # Set background color (lightest green)
        self.bg_color = self.colors[0]
        
        # Define some Game Boy sprites (8x8 or 8x16 pixels)
        # Format: 2-bit per pixel (0-3), row major order
        self.sprites = {
            # 8x8 sprites
            'player': [
                0,0,0,1,1,0,0,0,
                0,0,1,2,2,1,0,0,
                0,0,1,2,2,1,0,0,
                0,1,2,3,3,2,1,0,
                0,1,2,3,3,2,1,0,
                0,1,1,2,2,1,1,0,
                0,1,0,1,1,0,1,0,
                0,0,0,1,1,0,0,0
            ],
            'heart': [
                0,1,1,0,1,1,0,0,
                1,3,3,1,3,3,1,0,
                1,3,3,3,3,3,1,0,
                1,3,3,3,3,3,1,0,
                0,1,3,3,3,1,0,0,
                0,0,1,3,1,0,0,0,
                0,0,0,1,0,0,0,0,
                0,0,0,0,0,0,0,0
            ],
            # 8x16 sprite (two 8x8 tiles)
            'pokemon': [
                # Top tile
                0,0,0,1,1,0,0,0,
                0,0,1,3,3,1,0,0,
                0,1,3,3,3,3,1,0,
                0,1,3,2,2,3,1,0,
                0,1,3,2,2,3,1,0,
                0,0,1,3,3,1,0,0,
                0,0,1,1,1,1,0,0,
                0,1,1,0,0,1,1,0,
                # Bottom tile
                0,1,1,0,0,1,1,0,
                0,1,0,0,0,0,1,0,
                0,1,0,0,0,0,1,0,
                0,1,0,0,0,0,1,0,
                0,1,0,0,0,0,1,0,
                0,1,0,0,0,0,1,0,
                0,0,1,0,0,1,0,0,
                0,0,0,1,1,0,0,0
            ],
            # Frame 1 (standing)
            "charmander" : [
                0,0,0,0,0,0,0,1,1,0,0,0,0,0,0,0,
                0,0,0,0,0,0,1,3,3,1,0,0,0,0,0,0,
                0,0,0,0,0,0,1,3,3,1,0,0,0,0,0,0,
                0,0,0,0,0,1,3,3,3,3,1,0,0,0,0,0,
                0,0,0,0,1,3,3,2,2,3,3,1,0,0,0,0,
                0,0,0,0,1,3,2,2,2,2,3,1,0,0,0,0,
                0,0,0,1,3,3,2,2,2,2,3,3,1,0,0,0,
                0,0,0,1,3,3,2,2,2,2,3,3,1,0,0,0,
                0,0,0,1,3,2,2,2,2,2,2,3,1,0,0,0,
                0,0,1,3,3,2,2,2,2,2,2,3,3,1,0,0,
                0,0,1,3,3,3,2,2,2,2,3,3,3,1,0,0,
                0,0,0,1,1,3,3,3,3,3,3,1,1,0,0,0,
                0,0,0,0,1,3,3,3,3,3,3,1,0,0,0,0,
                0,0,0,0,1,3,1,0,0,1,3,1,0,0,0,0,
                0,0,0,0,1,1,0,0,0,0,1,1,0,0,0,0,
                0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0
            ]
        }
        
        # Sprite positions
        self.sprite_pos = {
            'player': [self.GB_WIDTH // 2 - 4, self.GB_HEIGHT // 2 - 4],
            'heart': [30, 30],
            'pokemon': [100, 50],
            "charmander": [200,50]
        }
        
        # Animation counter
        self.anim_counter = 0
        
    def draw_sprite(self, sprite_data, x, y, width=8, height=8):
        """Draw a sprite on the Game Boy screen"""
        for row in range(height):
            for col in range(width):
                # Get the color index from sprite data
                idx = row * width + col
                if idx < len(sprite_data):
                    color_idx = sprite_data[idx]
                    # Draw the pixel if it's not transparent (0)
                    if color_idx > 0:
                        self.gb_screen.set_at((x + col, y + row), self.colors[color_idx])
    
    def draw_background(self):
        """Draw a background pattern"""
        for y in range(0, self.GB_HEIGHT, 4):
            for x in range(0, self.GB_WIDTH, 4):
                # Create a simple pattern
                pattern_idx = ((x // 4) % 2) ^ ((y // 4) % 2)
                color = self.colors[pattern_idx]
                pygame.draw.rect(self.gb_screen, color, (x, y, 4, 4))
    
    def run(self):
        clock = pygame.time.Clock()
        running = True
        
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
            
            # Clear the Game Boy screen
            self.gb_screen.fill(self.bg_color)
            
            # Draw background
            self.draw_background()
            
            # Draw sprites
            self.draw_sprite(self.sprites['player'], 
                            self.sprite_pos['player'][0], 
                            self.sprite_pos['player'][1])
            
            self.draw_sprite(self.sprites['heart'], 
                            self.sprite_pos['heart'][0], 
                            self.sprite_pos['heart'][1])
            
            # Draw 8x16 sprite
            self.draw_sprite(self.sprites['pokemon'], 
                            self.sprite_pos['pokemon'][0], 
                            self.sprite_pos['pokemon'][1], 8, 16)
            
            # Draw 8x16 sprite
            self.draw_sprite(self.sprites['charmander'], 
                            self.sprite_pos['charmander'][0], 
                            self.sprite_pos['charmander'][1], 16, 16)
            
            # Animate the player sprite
            self.sprite_pos['player'][1] += int(0.5 * pygame.math.Vector2(0, 1).rotate(self.anim_counter).y)
            self.anim_counter += 2
            
            # Scale the Game Boy screen to display size and draw
            scaled_screen = pygame.transform.scale(self.gb_screen, (self.WIDTH, self.HEIGHT))
            self.screen.blit(scaled_screen, (0, 0))
            
            # Draw a Game Boy frame
            pygame.draw.rect(self.screen, (50, 50, 50), (0, 0, self.WIDTH, self.HEIGHT), 10)
            pygame.draw.rect(self.screen, (80, 80, 80), (10, 10, self.WIDTH-20, self.HEIGHT-20), 4)
            
            # Draw instructions
            font = pygame.font.SysFont(None, 20)
            text = font.render("Game Boy Sprite Rendering - ESC to exit", True, (30, 30, 30))
            self.screen.blit(text, (10, self.HEIGHT - 25))
            
            pygame.display.flip()
            clock.tick(30)
        
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    renderer = GameBoyRenderer()
    renderer.run()

