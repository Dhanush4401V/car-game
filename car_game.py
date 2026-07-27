import pygame
import random
import math
from enum import Enum

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)

# Create screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Simple Car Game")
clock = pygame.time.Clock()
font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 24)

class GameState(Enum):
    PLAYING = 1
    GAME_OVER = 2
    PAUSE = 3

class Car:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 40
        self.height = 60
        self.velocity_x = 0
        self.velocity_y = 0
        self.speed = 5
        self.max_speed = 10
        self.rotation = 0
        self.health = 100
        self.score = 0
        
    def handle_input(self, keys):
        """Handle keyboard input for car movement"""
        self.velocity_x = 0
        self.velocity_y = 0
        
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.velocity_y = -self.speed
            self.rotation = 0
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.velocity_y = self.speed
            self.rotation = 180
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.velocity_x = -self.speed
            self.rotation = 270
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.velocity_x = self.speed
            self.rotation = 90
            
        # Diagonal movements
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and (keys[pygame.K_LEFT] or keys[pygame.K_a]):
            self.rotation = 315
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and (keys[pygame.K_RIGHT] or keys[pygame.K_d]):
            self.rotation = 45
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and (keys[pygame.K_LEFT] or keys[pygame.K_a]):
            self.rotation = 225
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and (keys[pygame.K_RIGHT] or keys[pygame.K_d]):
            self.rotation = 135
    
    def update(self):
        """Update car position"""
        self.x += self.velocity_x
        self.y += self.velocity_y
        
        # Boundary collision
        if self.x < 0:
            self.x = 0
        if self.x + self.width > SCREEN_WIDTH:
            self.x = SCREEN_WIDTH - self.width
        if self.y < 0:
            self.y = 0
        if self.y + self.height > SCREEN_HEIGHT:
            self.y = SCREEN_HEIGHT - self.height
    
    def draw(self, surface):
        """Draw the car"""
        # Main body
        pygame.draw.rect(surface, RED, (self.x, self.y, self.width, self.height))
        
        # Windows
        pygame.draw.rect(surface, BLUE, (self.x + 5, self.y + 10, 10, 15))
        pygame.draw.rect(surface, BLUE, (self.x + 25, self.y + 10, 10, 15))
        
        # Direction indicator (front arrow)
        if self.rotation == 0:  # Up
            pygame.draw.polygon(surface, YELLOW, [(self.x + 20, self.y - 5), (self.x + 15, self.y + 5), (self.x + 25, self.y + 5)])
        elif self.rotation == 180:  # Down
            pygame.draw.polygon(surface, YELLOW, [(self.x + 20, self.y + 65), (self.x + 15, self.y + 55), (self.x + 25, self.y + 55)])
        elif self.rotation == 90:  # Right
            pygame.draw.polygon(surface, YELLOW, [(self.x + 45, self.y + 30), (self.x + 35, self.y + 25), (self.x + 35, self.y + 35)])
        elif self.rotation == 270:  # Left
            pygame.draw.polygon(surface, YELLOW, [(self.x - 5, self.y + 30), (self.x + 5, self.y + 25), (self.x + 5, self.y + 35)])
    
    def get_rect(self):
        """Return rect for collision detection"""
        return pygame.Rect(self.x, self.y, self.width, self.height)

class Obstacle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.width = 50
        self.height = 50
        self.velocity_y = 2
    
    def update(self):
        """Move obstacle down"""
        self.y += self.velocity_y
    
    def draw(self, surface):
        """Draw obstacle"""
        pygame.draw.rect(surface, DARK_GRAY, (self.x, self.y, self.width, self.height))
        pygame.draw.rect(surface, YELLOW, (self.x + 5, self.y + 5, 40, 40), 3)
    
    def get_rect(self):
        """Return rect for collision detection"""
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def is_off_screen(self):
        """Check if obstacle is below screen"""
        return self.y > SCREEN_HEIGHT

class Coin:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.radius = 8
        self.velocity_y = 1
    
    def update(self):
        """Move coin down"""
        self.y += self.velocity_y
    
    def draw(self, surface):
        """Draw coin"""
        pygame.draw.circle(surface, YELLOW, (self.x, self.y), self.radius)
        pygame.draw.circle(surface, YELLOW, (self.x, self.y), self.radius - 2, 2)
    
    def get_rect(self):
        """Return rect for collision detection"""
        return pygame.Rect(self.x - self.radius, self.y - self.radius, self.radius * 2, self.radius * 2)
    
    def is_off_screen(self):
        """Check if coin is below screen"""
        return self.y > SCREEN_HEIGHT

class Game:
    def __init__(self):
        self.state = GameState.PLAYING
        self.car = Car(SCREEN_WIDTH // 2 - 20, SCREEN_HEIGHT - 80)
        self.obstacles = []
        self.coins = []
        self.spawn_timer = 0
        self.coin_spawn_timer = 0
        self.level = 1
        self.game_over_timer = 0
    
    def spawn_obstacle(self):
        """Spawn a random obstacle"""
        x = random.randint(0, SCREEN_WIDTH - 50)
        self.obstacles.append(Obstacle(x, -50))
    
    def spawn_coin(self):
        """Spawn a random coin"""
        x = random.randint(10, SCREEN_WIDTH - 10)
        self.coins.append(Coin(x, -20))
    
    def handle_events(self):
        """Handle pygame events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return False
                if event.key == pygame.K_SPACE:
                    if self.state == GameState.PLAYING:
                        self.state = GameState.PAUSE
                    elif self.state == GameState.PAUSE:
                        self.state = GameState.PLAYING
                if event.key == pygame.K_r and self.state == GameState.GAME_OVER:
                    self.__init__()
        return True
    
    def update(self):
        """Update game state"""
        if self.state == GameState.PLAYING:
            keys = pygame.key.get_pressed()
            self.car.handle_input(keys)
            self.car.update()
            
            # Spawn obstacles
            self.spawn_timer += 1
            if self.spawn_timer > max(60 - self.level * 5, 20):
                self.spawn_obstacle()
                self.spawn_timer = 0
            
            # Spawn coins
            self.coin_spawn_timer += 1
            if self.coin_spawn_timer > 120:
                self.spawn_coin()
                self.coin_spawn_timer = 0
            
            # Update obstacles
            for obstacle in self.obstacles[:]:
                obstacle.update()
                if obstacle.is_off_screen():
                    self.obstacles.remove(obstacle)
                    self.car.score += 10
                else:
                    # Check collision with car
                    if self.car.get_rect().colliderect(obstacle.get_rect()):
                        self.car.health -= 20
                        self.obstacles.remove(obstacle)
                        if self.car.health <= 0:
                            self.state = GameState.GAME_OVER
                            self.game_over_timer = 0
            
            # Update coins
            for coin in self.coins[:]:
                coin.update()
                if coin.is_off_screen():
                    self.coins.remove(coin)
                else:
                    # Check collision with car
                    if self.car.get_rect().colliderect(coin.get_rect()):
                        self.car.score += 50
                        self.car.health = min(self.car.health + 10, 100)
                        self.coins.remove(coin)
            
            # Update level
            if self.car.score % 500 == 0 and self.car.score > 0:
                self.level = self.car.score // 500 + 1
        
        elif self.state == GameState.GAME_OVER:
            self.game_over_timer += 1
    
    def draw(self):
        """Draw everything"""
        screen.fill(BLACK)
        
        # Draw road lines
        for y in range(0, SCREEN_HEIGHT, 40):
            pygame.draw.line(screen, GRAY, (SCREEN_WIDTH // 2, y), (SCREEN_WIDTH // 2, y + 20), 2)
        
        # Draw game objects
        self.car.draw(screen)
        
        for obstacle in self.obstacles:
            obstacle.draw(screen)
        
        for coin in self.coins:
            coin.draw(screen)
        
        # Draw HUD
        score_text = font.render(f"Score: {self.car.score}", True, WHITE)
        health_text = font.render(f"Health: {self.car.health}", True, WHITE)
        level_text = small_font.render(f"Level: {self.level}", True, WHITE)
        
        screen.blit(score_text, (10, 10))
        screen.blit(health_text, (10, 50))
        screen.blit(level_text, (SCREEN_WIDTH - 150, 10))
        
        # Draw health bar
        pygame.draw.rect(screen, GRAY, (10, 90, 200, 20))
        pygame.draw.rect(screen, GREEN, (10, 90, 200 * self.car.health // 100, 20))
        pygame.draw.rect(screen, WHITE, (10, 90, 200, 20), 2)
        
        # Draw pause message
        if self.state == GameState.PAUSE:
            pause_text = font.render("PAUSED", True, YELLOW)
            resume_text = small_font.render("Press SPACE to resume", True, WHITE)
            screen.blit(pause_text, (SCREEN_WIDTH // 2 - 80, SCREEN_HEIGHT // 2 - 40))
            screen.blit(resume_text, (SCREEN_WIDTH // 2 - 110, SCREEN_HEIGHT // 2 + 10))
        
        # Draw game over message
        if self.state == GameState.GAME_OVER:
            game_over_text = font.render("GAME OVER", True, RED)
            final_score_text = font.render(f"Final Score: {self.car.score}", True, WHITE)
            restart_text = small_font.render("Press R to restart", True, WHITE)
            screen.blit(game_over_text, (SCREEN_WIDTH // 2 - 130, SCREEN_HEIGHT // 2 - 60))
            screen.blit(final_score_text, (SCREEN_WIDTH // 2 - 160, SCREEN_HEIGHT // 2))
            screen.blit(restart_text, (SCREEN_WIDTH // 2 - 100, SCREEN_HEIGHT // 2 + 60))
        
        # Draw instructions
        instructions = [
            "Arrow Keys/WASD: Move",
            "SPACE: Pause",
            "ESC: Quit",
            "Avoid obstacles, collect coins!"
        ]
        for i, instruction in enumerate(instructions):
            text = small_font.render(instruction, True, GRAY)
            screen.blit(text, (SCREEN_WIDTH - 280, SCREEN_HEIGHT - 120 + i * 25))
        
        pygame.display.flip()
    
    def run(self):
        """Main game loop"""
        running = True
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            clock.tick(60)  # 60 FPS
        
        pygame.quit()

if __name__ == "__main__":
    game = Game()
    game.run()
