
import pygame
from config import *
from assets import load_image
from bullet import Bullet



class Player:
    """El jugador controlado por el usuario"""

    def __init__(self, x, y, color=PLAYER_COLOR, speed=PLAYER_SPEED, image_name=PLAYER_IMAGE):
        """Inicializa el jugador con una posición, un tamaño y la imagen de la nave"""
        self.image = load_image(image_name, width=PLAYER_WIDTH)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.mask = pygame.mask.from_surface(self.image)  # Reto 20: píxeles de la nave, para las colisiones precisas
        self.start_position = (x, y)  # Guarda el punto de aparición para los reinicios
        self.color = color
        self.speed = speed
        self.start_speed = speed  # Guarda la velocidad inicial para los reinicios
        self.lives = PLAYER_LIVES
        self.invulnerable_until = 0  # Tiempo de partida (ms) hasta el que el jugador no puede recibir daño
        self.shield_until = 0  # Tiempo de partida (ms) hasta el que el escudo protege al jugador
        self.speed_boost = 0  # Velocidad extra del power-up de velocidad
        self.speed_boost_until = 0  # Tiempo de partida (ms) en el que termina el aumento de velocidad
        self.last_shot_time = -SHOOT_COOLDOWN  # Reto 18: momento del último disparo (así puede disparar nada más empezar)

    def moveArrows(self):
        """Actualiza la posición del jugador según las flechas del teclado"""
        keys = pygame.key.get_pressed()  # Obtiene el estado de todas las teclas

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
        """Actualiza la posición del jugador según las teclas WASD"""
        keys = pygame.key.get_pressed()  # Obtiene el estado de todas las teclas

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
        """Reto 18: crea un disparo desde la punta de la nave si ha pasado el tiempo de espera. Si no, devuelve None"""
        if now - self.last_shot_time < SHOOT_COOLDOWN:
            return None  # Todavía no puede volver a disparar
        self.last_shot_time = now
        return Bullet(self.rect.centerx, self.rect.top, BULLET_SPEED)

    def reset_position(self):
        """Devuelve al jugador a su posición inicial"""
        self.rect.topleft = self.start_position

    def change_speed(self, amount):
        """Cambia la velocidad en la cantidad indicada, sin salirse de los límites mínimo y máximo"""
        self.speed = max(PLAYER_MIN_SPEED, min(PLAYER_MAX_SPEED, self.speed + amount))

    def reset_speed(self):
        """Restaura la velocidad inicial del jugador"""
        self.speed = self.start_speed

    def is_alive(self):
        """Devuelve True mientras al jugador le queden vidas"""
        return self.lives > 0

    def is_invulnerable(self, now):
        """Devuelve True si el jugador no puede recibir daño en el tiempo de partida indicado"""
        return now < self.invulnerable_until or self.has_shield(now)

    def has_shield(self, now):
        """Devuelve True mientras el power-up de escudo esté activo"""
        return now < self.shield_until

    def current_speed(self):
        """Velocidad base más el aumento temporal, si lo hay"""
        return self.speed + self.speed_boost

    def activate_speed_boost(self, now):
        """Aumenta la velocidad temporalmente (power-up de velocidad)"""
        self.speed_boost = SPEED_BOOST_AMOUNT
        self.speed_boost_until = now + POWERUP_DURATION

    def activate_shield(self, now):
        """Hace al jugador invulnerable temporalmente (power-up de escudo)"""
        self.shield_until = now + POWERUP_DURATION

    def add_life(self):
        """Recupera una vida, sin pasar nunca del máximo (power-up de vida)"""
        self.lives = min(PLAYER_MAX_LIVES, self.lives + 1)

    def update_effects(self, now):
        """Quita los efectos temporales cuya duración ha terminado"""
        if self.speed_boost and now >= self.speed_boost_until:
            self.speed_boost = 0
        # El escudo no necesita limpieza: has_shield() compara con shield_until en cada fotograma

    def reset_effects(self):
        """Quita todos los efectos de los power-ups"""
        self.speed_boost = 0
        self.speed_boost_until = 0
        self.shield_until = 0

    def take_hit(self, now):
        """Pierde una vida salvo que sea invulnerable. Devuelve True si se ha perdido una vida"""
        if self.is_invulnerable(now):
            return False
        self.lives -= 1
        self.invulnerable_until = now + INVULNERABILITY_TIME
        return True

    def reset_lives(self):
        """Restaura las vidas iniciales y quita cualquier invulnerabilidad"""
        self.lives = PLAYER_LIVES
        self.invulnerable_until = 0

    def keep_inside_screen(self):
        """Limita el rect del jugador para que nunca salga de la ventana"""
        self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))

    def draw(self, surface, now=0):
        """Dibuja al jugador en la superficie indicada, parpadeando mientras es invulnerable"""
        # Solo parpadea con la invulnerabilidad tras un golpe; el escudo se muestra con un contorno
        if now < self.invulnerable_until and (now // BLINK_INTERVAL) % 2 == 0:
            return  # No se dibuja en intervalos alternos para crear el efecto de parpadeo
        surface.blit(self.image, self.rect)
        if self.has_shield(now):
            pygame.draw.rect(surface, (255, 255, 255), self.rect.inflate(12, 12), 3)
