
import pygame
from config import *
from assets import load_image
from bullet import Bullet



class Player:
    """The player controlled by the user"""

    def __init__(self, x, y, color=PLAYER_COLOR, speed=PLAYER_SPEED, image_name=PLAYER_IMAGE):
        """Initialize the player with a position, a size and the ship image"""
        self.image = load_image(image_name, width=PLAYER_WIDTH)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.mask = pygame.mask.from_surface(self.image)  # Challenge 20: ship pixels, for precise collisions
        self.start_position = (x, y)  # Save the spawn point for restarts
        self.color = color
        self.speed = speed
        self.start_speed = speed  # Save the starting speed for restarts
        self.lives = PLAYER_LIVES
        self.invulnerable_until = 0  # Game time (ms) until which the player cannot be damaged
        self.shield_until = 0  # Game time (ms) until which the shield protects the player
        self.speed_boost = 0  # Extra speed from the speed power-up
        self.speed_boost_until = 0  # Game time (ms) when the speed boost ends
        self.last_shot_time = -SHOOT_COOLDOWN  # Challenge 18: time of the last shot (so it can shoot right at the start)

    def moveArrows(self):
        """Update the player's position using the arrow keys"""
        keys = pygame.key.get_pressed()  # Get the state of all keys

        if keys[pygame.K_LEFT]:
            self.rect.x -= self.current_speed()
        if keys[pygame.K_RIGHT]:
            self.rect.x += self.current_speed()
        if keys[pygame.K_UP]:
            self.rect.y -= self.current_speed()
        if keys[pygame.K_DOWN]:
            self.rect.y += self.current_speed()

        self.keep_inside_screen()

    def moveWASD(self):
        """Update the player's position using the WASD keys"""
        keys = pygame.key.get_pressed()  # Get the state of all keys

        if keys[pygame.K_a]:
            self.rect.x -= self.current_speed()
        if keys[pygame.K_d]:
            self.rect.x += self.current_speed()
        if keys[pygame.K_w]:
            self.rect.y -= self.current_speed()
        if keys[pygame.K_s]:
            self.rect.y += self.current_speed()

        self.keep_inside_screen()

    def shoot(self, now):
        """Challenge 18: create a shot from the tip of the ship if the waiting time has passed. Otherwise, return None"""
        if now - self.last_shot_time < SHOOT_COOLDOWN:
            return None  # Cannot shoot again yet
        self.last_shot_time = now
        return Bullet(self.rect.centerx, self.rect.top, BULLET_SPEED)

    def reset_shot_timer(self):
        """Allow shooting right away; needed because the game clock goes back to zero on restart"""
        self.last_shot_time = -SHOOT_COOLDOWN

    def reset_position(self):
        """Move the player back to their starting position"""
        self.rect.topleft = self.start_position

    def change_speed(self, amount):
        """Change the speed by the given amount, without going outside the minimum and maximum limits"""
        self.speed = max(PLAYER_MIN_SPEED, min(PLAYER_MAX_SPEED, self.speed + amount))

    def reset_speed(self):
        """Restore the player's starting speed"""
        self.speed = self.start_speed

    def is_alive(self):
        """Return True while the player has lives left"""
        return self.lives > 0

    def is_invulnerable(self, now):
        """Return True if the player cannot be damaged at the given game time"""
        return now < self.invulnerable_until or self.has_shield(now)

    def has_shield(self, now):
        """Return True while the shield power-up is active"""
        return now < self.shield_until

    def current_speed(self):
        """Base speed plus the temporary boost, if any"""
        return self.speed + self.speed_boost

    def activate_speed_boost(self, now):
        """Increase the speed temporarily (speed power-up)"""
        self.speed_boost = SPEED_BOOST_AMOUNT
        self.speed_boost_until = now + POWERUP_DURATION

    def activate_shield(self, now):
        """Make the player invulnerable temporarily (shield power-up)"""
        self.shield_until = now + POWERUP_DURATION

    def add_life(self):
        """Get back one life, never going over the maximum (life power-up)"""
        self.lives = min(PLAYER_MAX_LIVES, self.lives + 1)

    def update_effects(self, now):
        """Remove the temporary effects whose time has run out"""
        if self.speed_boost and now >= self.speed_boost_until:
            self.speed_boost = 0
        # The shield needs no cleanup: has_shield() compares with shield_until every frame

    def reset_effects(self):
        """Remove all power-up effects"""
        self.speed_boost = 0
        self.speed_boost_until = 0
        self.shield_until = 0

    def take_hit(self, now):
        """Lose a life unless invulnerable. Return True if a life was lost"""
        if self.is_invulnerable(now):
            return False
        self.lives -= 1
        self.invulnerable_until = now + INVULNERABILITY_TIME
        return True

    def reset_lives(self):
        """Restore the starting lives and remove any invulnerability"""
        self.lives = PLAYER_LIVES
        self.invulnerable_until = 0

    def keep_inside_screen(self):
        """Limit the player's rect so it never leaves the window"""
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

    def draw(self, surface, now=0):
        """Draw the player on the given surface, blinking while invulnerable"""
        # It only blinks with the invulnerability after a hit; the shield is shown with an outline
        if now < self.invulnerable_until and (now // BLINK_INTERVAL) % 2 == 0:
            return  # Not drawn on alternate intervals to create the blinking effect
        surface.blit(self.image, self.rect)
        if self.has_shield(now):
            pygame.draw.rect(surface, (255, 255, 255), self.rect.inflate(12, 12), 3)
