import constants
import pygame
from logger import log_event

from circleshape import CircleShape   

class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, constants.LINE_WIDTH)

    def update(self, dt: float) -> None:
           self.position += self.velocity * dt

    def split(self):
        if self.radius > constants.ASTEROID_MIN_RADIUS:
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            new_velocity = self.velocity.rotate(90) * 1.2
            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = new_velocity
            asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid2.velocity = -new_velocity
            self.kill()
            log_event("asteroid_split")
            return [asteroid1, asteroid2]
        else:
            log_event("asteroid_killed")
            self.kill()
            return []