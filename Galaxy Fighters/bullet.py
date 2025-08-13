from settings import BULLET_VELOCITY, WIDTH, MAX_BULLETS, BULLET_WIDTH, BULLET_HEIGHT, WHITE, HEIGHT
import pygame
import os
pygame.font.init()
WINNER_FONT = pygame.font.SysFont('comicsans', 40)
HEALTH_FONT = pygame.font.SysFont('comicsans', 40)
pygame.mixer.init()

class Bullet:
    def __init__(self, spaceship1_bullets, spaceship2_bullets,spaceship1_rect, spaceship2_rect, screen):
        self.spaceship1_bullets = spaceship1_bullets
        self.spaceship2_bullets = spaceship2_bullets
        self.spaceship1_rect = spaceship1_rect
        self.spaceship2_rect = spaceship2_rect
        self.spaceship1_hit = pygame.USEREVENT + 1
        self.spaceship2_hit = pygame.USEREVENT + 2
        self.spaceship1_health = 10
        self.spaceship2_health = 10
        self.screen = screen
        self.bullet_fire_sound = pygame.mixer.Sound (os.path.join('Assets', 'Gun_fire.mp3'))
        self.bullet_hit_sound = pygame.mixer.Sound(os.path.join('Assets', 'collision.mp3'))

    def bullet_movement(self):
        for bullet in self.spaceship1_bullets:
            bullet.x += BULLET_VELOCITY
            if self.spaceship2_rect.colliderect(bullet):
                pygame.event.post(pygame.event.Event(self.spaceship2_hit))
                self.spaceship1_bullets.remove(bullet)
            elif bullet.x > WIDTH:
                self.spaceship1_bullets.remove(bullet)
        
        for bullet in self.spaceship2_bullets:
            bullet.x -= BULLET_VELOCITY
            if self.spaceship1_rect.colliderect(bullet):
                pygame.event.post(pygame.event.Event(self.spaceship1_hit))
                self.spaceship2_bullets.remove(bullet)
            elif bullet.x < 0:
                self.spaceship2_bullets.remove(bullet)
    
    def bullet_fire(self, events):
        for event in events:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q and len(self.spaceship1_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(self.spaceship1_rect.x + self.spaceship1_rect.width, self.spaceship1_rect.y + self.spaceship1_rect.height //2 - 2, BULLET_WIDTH, BULLET_HEIGHT)
                    self.spaceship1_bullets.append(bullet)
                    self.bullet_fire_sound.play()
                    
                if event.key == pygame.K_SPACE and len(self.spaceship2_bullets) < MAX_BULLETS:
                    bullet = pygame.Rect(self.spaceship2_rect.x, self.spaceship2_rect.y + self.spaceship2_rect.height//2 - 2, 10, 5)
                    self.spaceship2_bullets.append(bullet)
                    self.bullet_fire_sound.play()
                    
    def bullet_hit(self, events):
        for event in events:
            if event.type == self.spaceship1_hit:
                self.spaceship1_health -= 1
                self.bullet_hit_sound.play()
            if event.type == self.spaceship2_hit:
                self.spaceship2_health -= 1
                self.bullet_hit_sound.play()
            
            winner_text = ""
            if self.spaceship1_health <= 0:
                winner_text = 'Right side Wins!!!'
            if self.spaceship2_health <= 0:
                winner_text = 'Left side Wins!!!'
            if winner_text != "":
                self.draw_winner(winner_text)
                break
            
    def draw_bullets(self):
        for bullet in self.spaceship1_bullets:
            pygame.draw.rect(self.screen, (255, 255, 0), bullet) 
        for bullet in self.spaceship2_bullets:
            pygame.draw.rect(self.screen, (255, 0, 0), bullet)  
        
        spaceship1_text = HEALTH_FONT.render('Health: ' + str(self.spaceship1_health), 1, WHITE)
        spaceship2_text = HEALTH_FONT.render('Health: '+ str(self.spaceship2_health), 1, WHITE)  
        self.screen.blit(spaceship1_text , (10, 10))
        self.screen.blit(spaceship2_text , (WIDTH - spaceship1_text.get_width() - 10, 10))
            
    def draw_winner(self, text):
        draw_text = WINNER_FONT.render(text, 1, WHITE)
        self.screen.blit(draw_text, (WIDTH//2 - draw_text.get_width()/2, HEIGHT/2 - draw_text.get_height()))
        pygame.display.update()
        pygame.time.delay(5000)
        
        
                
                