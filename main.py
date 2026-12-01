import pygame
from config import *
from player import Player
from obstacle import Obstacle
from powerup import PowerUp
from scores import top_scores, save_score
from background import Background
from sounds import play_sound
from collision import precise_collision
from enemy import Enemy
from progress import load_unlocked_level, save_unlocked_level

# Inicializa Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Player Game")
clock = pygame.time.Clock()
current_level = 0  # Reto 24: posición en LEVELS del nivel que se juega (0 = nivel 1)
level = LEVELS[current_level]  # Ajustes del nivel actual
background = Background(level["background"])  # Reto 17: fondo con imagen (Reto 24: el del nivel)

# Crea el objeto del jugador
player = Player(375, 530)
player2 = Player(100, 100, PLAYER_COLOR2,2, PLAYER_IMAGE2)  # Crea el objeto del segundo jugador

selecting_players = True  # El juego empieza en la pantalla de selección del número de jugadores
selecting_level = False  # Reto 26: True mientras se muestra el menú para elegir nivel
unlocked_level = load_unlocked_level()  # Reto 27: nivel más alto que se puede jugar (se lee de progress.txt)
num_players = 1  # Número de jugadores elegido en la pantalla de selección (1 o 2)
active_players = []  # Jugadores que participan en la partida actual

obstacles = [] # Lista para guardar los obstáculos
powerups = []  # Lista para guardar los power-ups que caen por la pantalla
bullets = []  # Reto 18: disparos de los jugadores
enemies = []  # Reto 22: naves enemigas
enemy_bullets = []  # Reto 22: disparos de las naves enemigas

# Reloj de partida: milisegundos de juego real. Solo avanza mientras se juega,
# así que las pausas, los menús y la pantalla de game over no cuentan para ningún temporizador.
game_time = 0
last_obstacle_spawn_time = 0  # Tiempo de partida en que apareció el último obstáculo
last_powerup_spawn_time = 0  # Tiempo de partida en que apareció el último power-up
last_enemy_spawn_time = 0  # Reto 22: tiempo de partida en que apareció la última nave enemiga

score = 0  # Inicializa la puntuación
best_scores = top_scores()  # Mejores puntuaciones leídas de scores.txt al empezar el juego
high_score = best_scores[0][1] if best_scores else 0  # Mejor puntuación guardada (se mantiene entre reinicios)
game_over = False  # Inicializa el estado de game over
level_complete = False  # Reto 25: True si la partida ha terminado porque se ha superado el nivel
paused = False  # Inicializa el estado de pausa
entering_name = False  # True mientras el jugador escribe su nombre tras un game over
player_name = ""  # Nombre que se está escribiendo

survival_time = 0  # Segundos que han sobrevivido los jugadores

font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 26)  # Se usa para las letras de los power-ups y los temporizadores de efectos

# BUCLE DEL JUEGO
running = True
while running:
    dt = clock.tick(FPS)  # Milisegundos desde el fotograma anterior

    # Gestiona los eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # Pantalla de selección del número de jugadores: solo se aceptan las teclas 1 y 2
        elif selecting_players:
            if event.type == pygame.KEYDOWN and event.unicode in ("1", "2"):
                num_players = int(event.unicode)
                active_players = [player, player2] if num_players == 2 else [player]
                selecting_players = False
                selecting_level = True  # Reto 26: después de elegir jugadores, se elige el nivel
        # Reto 26: menú de niveles: se elige el nivel con las teclas 1 a 4
        elif selecting_level:
            # Reto 27: solo se aceptan las teclas de los niveles desbloqueados
            if event.type == pygame.KEYDOWN and event.unicode in [str(number) for number in range(1, unlocked_level + 1)]:
                current_level = int(event.unicode) - 1  # La tecla 1 es la posición 0 de LEVELS
                selecting_level = False
                # Reto 24: carga los ajustes y el fondo del nivel que se va a jugar
                level = LEVELS[current_level]
                background = Background(level["background"])
                # Pone el reloj de partida a cero cuando la partida empieza de verdad
                game_time = 0
                last_obstacle_spawn_time = 0
                last_powerup_spawn_time = 0
                last_enemy_spawn_time = 0
        # Introducción del nombre tras un game over: las letras forman el nombre, RETROCESO borra, ENTER guarda
        elif entering_name:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    save_score(player_name.strip() or DEFAULT_PLAYER_NAME, score)
                    best_scores = top_scores()  # Recarga para que la nueva puntuación aparezca en el ranking
                    entering_name = False
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                elif event.unicode.isprintable() and event.unicode not in ("", ";") and len(player_name) < MAX_NAME_LENGTH:
                    player_name += event.unicode  # ";" no se permite porque separa el nombre y la puntuación en el archivo
        # Activa o quita la pausa con ESC (solo mientras la partida sigue en marcha)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and not game_over:
            paused = not paused
        # Cambia la velocidad del jugador 1 con + y - (KEYDOWN se dispara una vez por pulsación)
        elif event.type == pygame.KEYDOWN and not game_over and not paused:
            if event.key in (pygame.K_PLUS, pygame.K_KP_PLUS) or event.unicode == "+":
                player.change_speed(PLAYER_SPEED_STEP)
            elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS) or event.unicode == "-":
                player.change_speed(-PLAYER_SPEED_STEP)
        # Reinicia con R tras un game over: lo resetea todo y vuelve a la pantalla de selección de jugadores
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_r and game_over:
            score = 0
            obstacles = []
            powerups = []
            bullets = []
            enemies = []
            enemy_bullets = []
            for each_player in (player, player2):
                each_player.reset_position()
                each_player.reset_lives()
                each_player.reset_effects()
            player.reset_speed()
            survival_time = 0
            game_over = False
            level_complete = False
            selecting_players = True  # Vuelve a la pantalla de jugadores; los temporizadores se reinician al elegir el nivel

    if not selecting_players and not selecting_level and not game_over and not paused:
        game_time += dt  # Avanza el reloj de partida solo mientras se juega
        background.update()  # Reto 23: el fondo se mueve (y se para en pausa y en game over)

        # Temporizador de supervivencia: solo se actualiza mientras se juega, así se congela en pausa y en game over
        survival_time = game_time // 1000

        # Dificultad creciente: cada POINTS_PER_DIFFICULTY_LEVEL puntos baja el retardo, hasta un mínimo
        difficulty_level = score // POINTS_PER_DIFFICULTY_LEVEL
        spawn_delay = max(MIN_SPAWN_OBSTACLE_DELAY, level["spawn_delay"] - difficulty_level * SPAWN_DELAY_DECREASE)  # Reto 24: parte del retardo del nivel

        # Lógica de aparición de OBSTÁCULOS
        if game_time - last_obstacle_spawn_time > spawn_delay:
            obstacles.append(Obstacle(speed_range=level["meteor_speed"]))  # Reto 24: velocidad según el nivel
            last_obstacle_spawn_time = game_time

        # Lógica de aparición de POWER-UPS
        if game_time - last_powerup_spawn_time > POWERUP_SPAWN_DELAY:
            powerups.append(PowerUp())
            last_powerup_spawn_time = game_time

        # Reto 22: aparece una nave enemiga cada cierto tiempo, sin pasar del máximo
        if game_time - last_enemy_spawn_time > level["enemy_spawn_delay"] and len(enemies) < ENEMY_MAX_COUNT:  # Reto 24: según el nivel
            enemies.append(Enemy(game_time, level["enemy_shoot_delay"]))
            last_enemy_spawn_time = game_time

        # Jugadores a los que aún les quedan vidas
        alive_players = [p for p in active_players if p.is_alive()]

        # Quita los efectos temporales que han caducado
        for alive_player in alive_players:
            alive_player.update_effects(game_time)

        # Mueve los power-ups y da su efecto al primer jugador que los toque
        remaining_powerups = []
        for powerup in powerups:
            powerup.move()
            collector = None
            for alive_player in alive_players:
                if alive_player.rect.colliderect(powerup.rect):
                    collector = alive_player
                    break
            if collector:
                powerup.apply(collector, game_time)
            elif not powerup.is_off_screen():
                remaining_powerups.append(powerup)
        powerups = remaining_powerups

        # Actualiza la posición de cada obstáculo
        for obstacle in obstacles:
            obstacle.move()
            # Un golpe cuesta una vida; el tiempo de invulnerabilidad evita perder varias vidas a la vez
            for alive_player in alive_players:
                if precise_collision(alive_player, obstacle):  # Reto 20: colisión precisa
                    if alive_player.take_hit(game_time):
                        play_sound(DAMAGE_SOUND)  # Reto 19: sonido de daño (solo si de verdad pierde una vida)

        # Reto 22: las naves enemigas se mueven, disparan y dañan al jugador que choque con ellas
        for enemy in enemies:
            enemy.move()
            enemy_bullet = enemy.shoot(game_time)
            if enemy_bullet:
                enemy_bullets.append(enemy_bullet)
            for alive_player in alive_players:
                if precise_collision(alive_player, enemy) and alive_player.take_hit(game_time):
                    play_sound(DAMAGE_SOUND)

        # Reto 22: los disparos enemigos bajan y quitan una vida al jugador que toquen
        remaining_enemy_bullets = []
        for enemy_bullet in enemy_bullets:
            enemy_bullet.move()
            hit_player = None
            for alive_player in alive_players:
                if precise_collision(alive_player, enemy_bullet):
                    hit_player = alive_player
                    break
            if hit_player:
                if hit_player.take_hit(game_time):
                    play_sound(DAMAGE_SOUND)
            elif not enemy_bullet.is_off_screen():
                remaining_enemy_bullets.append(enemy_bullet)
        enemy_bullets = remaining_enemy_bullets

        # Reto 18: cada jugador vivo dispara mientras mantiene pulsada su tecla de disparo
        keys = pygame.key.get_pressed()
        shooters = [(player, pygame.K_SPACE)]  # El jugador 1 dispara con ESPACIO
        if num_players == 2:
            shooters.append((player2, pygame.K_LSHIFT))  # El jugador 2 dispara con SHIFT izquierdo
        for shooter, shoot_key in shooters:
            if shooter.is_alive() and keys[shoot_key]:
                new_bullet = shooter.shoot(game_time)
                if new_bullet:
                    bullets.append(new_bullet)
                    play_sound(SHOOT_SOUND)  # Reto 19: sonido de disparo

        # Reto 18: mueve los disparos y destruye el meteorito que toquen (puntos extra)
        remaining_bullets = []
        for bullet in bullets:
            bullet.move()
            hit_obstacle = None
            for obstacle in obstacles:
                if precise_collision(bullet, obstacle):  # Reto 20: colisión precisa
                    hit_obstacle = obstacle
                    break
            # Reto 22: si no ha tocado ningún meteorito, mira si toca alguna nave enemiga
            hit_enemy = None
            if not hit_obstacle:
                for enemy in enemies:
                    if precise_collision(bullet, enemy):
                        hit_enemy = enemy
                        break
            if hit_enemy:
                if hit_enemy.take_hit():  # True si la nave se ha quedado sin vidas
                    enemies.remove(hit_enemy)
                    play_sound(EXPLOSION_SOUND)
                    score += ENEMY_POINTS
                    high_score = max(high_score, score)
            elif hit_obstacle:
                obstacles.remove(hit_obstacle)  # El meteorito destruido desaparece
                obstacles.extend(hit_obstacle.split())  # Reto 21: si era grande, en su lugar aparecen dos trozos
                play_sound(EXPLOSION_SOUND)  # Reto 19: sonido de explosión
                score += METEOR_POINTS
                high_score = max(high_score, score)
            elif not bullet.is_off_screen():
                remaining_bullets.append(bullet)  # El disparo sigue su camino
        bullets = remaining_bullets

        # La partida termina cuando todos los jugadores activos se quedan sin vidas
        if not any(p.is_alive() for p in active_players):
            game_over = True
            entering_name = True  # Pide el nombre del jugador antes de permitir reiniciar
            player_name = ""

        # Reto 25: si los jugadores aguantan LEVEL_DURATION, el nivel se termina
        elif game_time >= LEVEL_DURATION:
            game_over = True  # Para la partida igual que un game over
            level_complete = True
            entering_name = True  # También se guarda la puntuación
            player_name = ""
            play_sound(LEVEL_COMPLETE_SOUND)
            # Reto 27: si era el último nivel desbloqueado (y no el último del juego), se desbloquea el siguiente
            next_level = current_level + 2  # current_level empieza en 0, así que el nivel siguiente es current_level + 2
            if next_level > unlocked_level and next_level <= len(LEVELS):
                unlocked_level = next_level
                save_unlocked_level(unlocked_level)

        # Elimina los obstáculos que han salido de la pantalla
        visible_obstacles = []
        for obstacle in obstacles:
            if not obstacle.is_off_screen():
                visible_obstacles.append(obstacle)
            else :
                score += 1  # Suma un punto por cada obstáculo que sale de la pantalla
                high_score = max(high_score, score)  # Actualiza el récord si se ha superado
        obstacles = visible_obstacles


        # Actualiza la posición de los jugadores que siguen vivos
        if player.is_alive():
            player.moveArrows()
        if num_players == 2 and player2.is_alive():
            player2.moveWASD()  # Actualiza la posición del segundo jugador

    background.draw(screen)  # Reto 17: dibuja la imagen de fondo

    # Pantalla de selección del número de jugadores
    if selecting_players:
        title_text = font.render("Number of players?", True, (255, 255, 255))
        options_text = font.render("Press 1 or 2", True, (255, 255, 255))
        screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, HEIGHT // 2 - title_text.get_height()))
        screen.blit(options_text, (WIDTH // 2 - options_text.get_width() // 2, HEIGHT // 2 + 10))

        # Mejores puntuaciones guardadas, de mayor a menor
        ranking_y = HEIGHT // 2 + 70
        ranking_title = font.render(f"TOP {TOP_SCORES_COUNT}", True, (255, 215, 0))
        screen.blit(ranking_title, (WIDTH // 2 - ranking_title.get_width() // 2, ranking_y))
        if not best_scores:
            empty_text = small_font.render("No scores yet", True, (200, 200, 200))
            screen.blit(empty_text, (WIDTH // 2 - empty_text.get_width() // 2, ranking_y + 40))
        for position, (name, saved_score) in enumerate(best_scores, start=1):
            entry_text = small_font.render(f"{position}. {name}  {saved_score}", True, (255, 255, 255))
            screen.blit(entry_text, (WIDTH // 2 - entry_text.get_width() // 2, ranking_y + 10 + position * 28))
        pygame.display.flip()
        continue  # No dibuja la partida hasta que se elijan los jugadores

    # Reto 26: menú de selección de nivel
    if selecting_level:
        title_text = font.render("Choose a level", True, (255, 255, 255))
        screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 150))
        for number, each_level in enumerate(LEVELS, start=1):
            # Reto 27: los niveles bloqueados salen en gris y con un aviso
            if number <= unlocked_level:
                option_text = font.render(f"{number}. {each_level['name']}", True, (255, 215, 0))
            else:
                option_text = font.render(f"{number}. {each_level['name']}  (locked)", True, (120, 120, 120))
            screen.blit(option_text, (WIDTH // 2 - option_text.get_width() // 2, 180 + number * 50))
        hint_text = small_font.render("Press 1" if unlocked_level == 1 else f"Press 1 to {unlocked_level}", True, (200, 200, 200))
        screen.blit(hint_text, (WIDTH // 2 - hint_text.get_width() // 2, 200 + (len(LEVELS) + 1) * 50))
        pygame.display.flip()
        continue  # No dibuja la partida hasta que se elija el nivel

    for active_player in active_players:
        if active_player.is_alive():
            active_player.draw(screen, game_time)  # Dibuja cada jugador que sigue vivo

    for obstacle in obstacles:
        obstacle.draw(screen)  # Dibuja cada obstáculo

    for powerup in powerups:
        powerup.draw(screen, small_font)  # Dibuja cada power-up

    for bullet in bullets:
        bullet.draw(screen)  # Reto 18: dibuja cada disparo

    for enemy in enemies:
        enemy.draw(screen)  # Reto 22: dibuja cada nave enemiga

    for enemy_bullet in enemy_bullets:
        enemy_bullet.draw(screen)  # Reto 22: dibuja cada disparo enemigo

    # Muestra la puntuación

    score_text = font.render(f"Score: {score}    High Score: {high_score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    # Muestra el tiempo de supervivencia
    # Reto 25: también muestra cuánto falta para terminar el nivel, en minutos y segundos
    seconds_left = max(0, (LEVEL_DURATION - game_time) // 1000)
    time_text = font.render(f"Time: {survival_time}s   Left: {seconds_left // 60}:{seconds_left % 60:02d}", True, (255, 255, 255))
    screen.blit(time_text, (10, 40))

    # Reto 24: muestra el nivel arriba a la derecha
    level_text = font.render(level["name"], True, (255, 215, 0))
    screen.blit(level_text, (WIDTH - level_text.get_width() - 10, 10))

    # Muestra la velocidad del jugador 1
    speed_text = font.render(f"Speed: {player.current_speed()}", True, (255, 255, 255))
    screen.blit(speed_text, (10, 70))

    # Muestra las vidas de cada jugador activo, en el color del jugador
    lives_y = 100
    for index, active_player in enumerate(active_players, start=1):
        lives_text = font.render(f"P{index} Lives: {active_player.lives}", True, active_player.color)
        screen.blit(lives_text, (10, lives_y))
        # Muestra junto a las vidas los segundos que le quedan a cada efecto temporal activo
        effects = []
        if active_player.speed_boost:
            effects.append(f"SPEED {(active_player.speed_boost_until - game_time) // 1000 + 1}s")
        if active_player.has_shield(game_time):
            effects.append(f"SHIELD {(active_player.shield_until - game_time) // 1000 + 1}s")
        if effects:
            effects_text = small_font.render("  ".join(effects), True, active_player.color)
            screen.blit(effects_text, (lives_text.get_width() + 25, lives_y + 4))
        lives_y += 30

    # Muestra el mensaje de game over si la partida ha terminado
    if game_over:
        if level_complete:
            game_over_text = font.render("LEVEL COMPLETE!", True, (0, 230, 120))  # Reto 25
        else:
            game_over_text = font.render("Game Over", True, (255, 0, 0))
        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - game_over_text.get_height() // 2))
        if entering_name:
            # Cuadro para escribir el nombre con un cursor parpadeante
            cursor = "_" if (pygame.time.get_ticks() // 500) % 2 == 0 else " "
            name_text = font.render(f"Enter your name: {player_name}{cursor}", True, (255, 255, 255))
            screen.blit(name_text, (WIDTH // 2 - name_text.get_width() // 2, HEIGHT // 2 + game_over_text.get_height()))
            hint_text = small_font.render("Press ENTER to save", True, (200, 200, 200))
            screen.blit(hint_text, (WIDTH // 2 - hint_text.get_width() // 2, HEIGHT // 2 + game_over_text.get_height() + 40))
        else:
            restart_text = font.render("Press R to restart", True, (255, 255, 255))
            screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + game_over_text.get_height()))

    # Muestra el mensaje de pausa si el juego está en pausa
    if paused:
        pause_text = font.render("PAUSE", True, (255, 255, 255))
        screen.blit(pause_text, (WIDTH // 2 - pause_text.get_width() // 2, HEIGHT // 2 - pause_text.get_height() // 2))

    pygame.display.flip()

# Cierra Pygame
pygame.quit()
