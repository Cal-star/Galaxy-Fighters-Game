import pygame
import os
from settings import WIDTH, HEIGHT, BORDER_WIDTH, BORDER_HEIGHT, BLACK, FPS
from bullet import Bullet
from spaceship import Spaceship



class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Galaxy Fighters")
        self.background = pygame.transform.scale(pygame.image.load(os.path.join('assets', 'BG.png')), (WIDTH, HEIGHT))
        self.border = pygame.Rect(WIDTH//2 - BORDER_WIDTH//2, 0, BORDER_WIDTH, BORDER_HEIGHT)
        self.spaceship1_bullets = []
        self.spaceship2_bullets = []
        self.spaceship = Spaceship(self.screen, self.border)
        self.bullet = Bullet(self.spaceship1_bullets, self.spaceship2_bullets, self.spaceship.spaceship1_rect, self.spaceship.spaceship2_rect, self.screen)
        self.clock = pygame.time.Clock()
        
    def main(self):
        run = True
        while run:
            self.clock.tick(FPS)
            events = pygame.event.get()
            
            for event in events:
                if event.type == pygame.QUIT:
                    run = False
            #updates
            self.spaceship.spaceship1_move()
            self.spaceship.spaceship2_move()
            self.bullet.bullet_movement()
            self.bullet.bullet_fire(events)
            self.bullet.bullet_hit(events)
            
            #draw
            self.draw()
            self.spaceship.draw()
            self.bullet.draw_bullets()
            
            pygame.display.update()
        pygame.quit()
    
    def draw(self):
        self.screen.blit(self.background, (0, 0))
        pygame.draw.rect(self.screen, BLACK, self.border)
        
    
    
    
        
    