from circleshape import CircleShape
import pygame
from constants import PLAYER_RADIUS, PLAYER_SHOOT_COOLDOWN, PLAYER_SHOOT_SPEED, PLAYER_SPEED, PLAYER_TRAIL_COUNT, PLAYER_TRAIL_FADE_TIME, PLAYER_TURN_SPEED, SHOT_RADIUS
from shot import Shot
class Player(CircleShape):
    def __init__(self, x,y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0
        self.trails = []
    # in the player class
    def triangle(self, rotation = None, position = None):
        if rotation is None:
            rotation = self.rotation
        if position is None:
            position = self.position
        forward = pygame.Vector2(0, 1).rotate(rotation)
        right = pygame.Vector2(0, 1).rotate(rotation + 90) * self.radius / 1.5
        a = position + forward * self.radius
        b = position - forward * self.radius - right
        c = position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        for i, trail in enumerate(self.trails):
            alpha = int(255 * (i / len(self.trails)))
            color = (255,255,255, alpha)
            trail_surface = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
            pygame.draw.polygon(trail_surface, color, self.triangle(trail[1], trail[0]), 2)
            screen.blit(trail_surface, (0,0))
        pygame.draw.polygon(screen, "white", self.triangle(), 2)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    def update(self, dt):
        self.timer -= dt
        # return super().update(dt)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rotate(dt)
        if keys[pygame.K_d]:
            self.rotate(-dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(-dt)
            self.rotate(-dt)
        if keys[pygame.K_SPACE]:
            self.shot()
        for ghost in self.trails:
            ghost[2] -= dt
        self.trails = [g for g in self.trails if g[2] > 0] 
    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt
        
    
        
        self.trails.append([self.position.copy(), self.rotation, PLAYER_TRAIL_FADE_TIME])
        if len(self.trails) > PLAYER_TRAIL_COUNT:
            self.trails.pop(0)

    def shot(self):
        if self.timer > 0:
            return
        self.timer = PLAYER_SHOOT_COOLDOWN
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        shot.velocity = pygame.Vector2(0, 1).rotate(self.rotation) * PLAYER_SHOOT_SPEED