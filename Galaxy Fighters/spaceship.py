import pygame
import os

from settings import  HEIGHT, WIDTH, SPACESHIP_WIDTH, SPACESHIP_HEIGHT, SPACESHIP_VELOCITY
class Spaceship:
    def __init__(self, screen, border):
        self.spaceship1 = pygame.transform.rotate(pygame.transform.scale(pygame.image.load(os.path.join('assets', 'spaceship_1.png')), (SPACESHIP_WIDTH, SPACESHIP_HEIGHT)), 270)
        self.spaceship2 = pygame.transform.rotate(pygame.transform.scale(pygame.image.load(os.path.join('assets', 'spaceship_2.png')), (SPACESHIP_WIDTH + 10, SPACESHIP_HEIGHT + 10)), 90)
        self.screen = screen
        self.spaceship1_rect = pygame.Rect(100, 200, SPACESHIP_WIDTH, SPACESHIP_HEIGHT)
        self.spaceship2_rect = pygame.Rect(700, 200, SPACESHIP_WIDTH, SPACESHIP_WIDTH)
        self.border = border
        
    def draw(self):
        self.screen.blit(self.spaceship1, (self.spaceship1_rect.x, self.spaceship1_rect.y))
        self.screen.blit(self.spaceship2, (self.spaceship2_rect.x, self.spaceship2_rect.y))
        
    def spaceship1_move(self):
        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_d] and self.spaceship1_rect.x + SPACESHIP_VELOCITY + self.spaceship1_rect.width < self.border.x:
            self.spaceship1_rect.x += SPACESHIP_VELOCITY
        if key_pressed[pygame.K_a] and self.spaceship1_rect.x - SPACESHIP_VELOCITY > 0:
            self.spaceship1_rect.x -= SPACESHIP_VELOCITY
        if key_pressed[pygame.K_w] and self.spaceship1_rect.y - SPACESHIP_VELOCITY > 0:
            self.spaceship1_rect.y -= SPACESHIP_VELOCITY
        if key_pressed[pygame.K_s] and self.spaceship1_rect.y + SPACESHIP_VELOCITY + self.spaceship1_rect.height < HEIGHT - 20:
            self.spaceship1_rect.y += SPACESHIP_VELOCITY
            
    def spaceship2_move(self):
        key_pressed = pygame.key.get_pressed()
        if key_pressed[pygame.K_RIGHT] and self.spaceship2_rect.x + SPACESHIP_VELOCITY + self.spaceship2_rect.width < WIDTH:
            self.spaceship2_rect.x += SPACESHIP_VELOCITY
        if key_pressed[pygame.K_LEFT] and self.spaceship2_rect.x - SPACESHIP_VELOCITY > self.border.x + self.border.width:
            self.spaceship2_rect.x -= SPACESHIP_VELOCITY
        if key_pressed[pygame.K_UP] and self.spaceship2_rect.y - SPACESHIP_VELOCITY > 0:
            self.spaceship2_rect.y -= SPACESHIP_VELOCITY
        if key_pressed[pygame.K_DOWN] and self.spaceship2_rect.y + SPACESHIP_VELOCITY + self.spaceship2_rect.height < HEIGHT - 20:
            self.spaceship2_rect.y += SPACESHIP_VELOCITY