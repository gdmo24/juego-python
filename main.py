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
from music import Music

# Initialize Pygame
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Moving Player Game")
clock = pygame.time.Clock()

# Background music: it already starts on the player selection screen
music = Music()
music.play()
current_level = 0  # Challenge 24: position in LEVELS of the level being played (0 = level 1)
level = LEVELS[current_level]  # Settings of the current level
background = Background(level["background"])  # Challenge 17: image background (Challenge 24: the level's one)

# Create the player object
player = Player(375, 530)
player2 = Player(100, 100, PLAYER_COLOR2,2, PLAYER_IMAGE2)  # Create the second player object

selecting_players = True  # The game starts on the number of players selection screen
selecting_level = False  # Challenge 26: True while the level selection menu is shown
unlocked_level = load_unlocked_level()  # Challenge 27: highest level that can be played (read from progress.txt)
num_players = 1  # Number of players chosen on the selection screen (1 or 2)
active_players = []  # Players taking part in the current game

obstacles = [] # List to store the obstacles
powerups = []  # List to store the power-ups falling down the screen
bullets = []  # Challenge 18: players' shots
enemies = []  # Challenge 22: enemy ships
enemy_bullets = []  # Challenge 22: enemy ships' shots

# Game clock: milliseconds of real play. It only moves forward while playing,
# so pauses, menus and the game over screen do not count for any timer.
game_time = 0
last_obstacle_spawn_time = 0  # Game time when the last obstacle appeared
last_powerup_spawn_time = 0  # Game time when the last power-up appeared
last_enemy_spawn_time = 0  # Challenge 22: game time when the last enemy ship appeared

score = 0  # Initialize the score
best_scores = top_scores()  # Best scores read from scores.txt when the game starts
high_score = best_scores[0][1] if best_scores else 0  # Best saved score (kept between restarts)
game_over = False  # Initialize the game over state
level_complete = False  # Challenge 25: True if the game ended because the level was completed
paused = False  # Initialize the pause state
entering_name = False  # True while the player types their name after a game over
player_name = ""  # Name being typed

survival_time = 0  # Seconds the players have survived

font = pygame.font.Font(None, 36)
small_font = pygame.font.Font(None, 26)  # Used for the power-up letters and the effect timers

# GAME LOOP
running = True
while running:
    dt = clock.tick(FPS)  # Milliseconds since the previous frame

    # Handle events
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        # M mutes or unmutes the music at any time (except while typing the name, where M is a letter)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_m and not entering_name:
            music.toggle_mute()
        # Number of players selection screen: only keys 1 and 2 are accepted
        elif selecting_players:
            if event.type == pygame.KEYDOWN and event.unicode in ("1", "2"):
                num_players = int(event.unicode)
                active_players = [player, player2] if num_players == 2 else [player]
                selecting_players = False
                selecting_level = True  # Challenge 26: after choosing the players, the level is chosen
        # Challenge 26: level menu: choose the level with keys 1 to 4
        elif selecting_level:
            # Challenge 27: only the keys of unlocked levels are accepted
            if event.type == pygame.KEYDOWN and event.unicode in [str(number) for number in range(1, unlocked_level + 1)]:
                current_level = int(event.unicode) - 1  # Key 1 is position 0 in LEVELS
                selecting_level = False
                # Challenge 24: load the settings and background of the level to play
                level = LEVELS[current_level]
                background = Background(level["background"])
                # Reset the game clock to zero when the game really starts
                game_time = 0
                last_obstacle_spawn_time = 0
                last_powerup_spawn_time = 0
                last_enemy_spawn_time = 0
        # Name entry after a game over: letters make up the name, BACKSPACE deletes, ENTER saves
        elif entering_name:
            if event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    save_score(player_name.strip() or DEFAULT_PLAYER_NAME, score)
                    best_scores = top_scores()  # Reload so the new score appears in the ranking
                    entering_name = False
                elif event.key == pygame.K_BACKSPACE:
                    player_name = player_name[:-1]
                elif event.unicode.isprintable() and event.unicode not in ("", ";") and len(player_name) < MAX_NAME_LENGTH:
                    player_name += event.unicode  # ";" is not allowed because it separates the name and the score in the file
        # Toggle pause with ESC (only while the game is running)
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE and not game_over:
            paused = not paused
            if paused:
                music.pause()
            else:
                music.resume()
        # Change player 1 speed with + and - (KEYDOWN fires once per key press)
        elif event.type == pygame.KEYDOWN and not game_over and not paused:
            if event.key in (pygame.K_PLUS, pygame.K_KP_PLUS) or event.unicode == "+":
                player.change_speed(PLAYER_SPEED_STEP)
            elif event.key in (pygame.K_MINUS, pygame.K_KP_MINUS) or event.unicode == "-":
                player.change_speed(-PLAYER_SPEED_STEP)
        # Restart with R after a game over: reset everything and go back to the player selection screen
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
                each_player.reset_shot_timer()  # Otherwise the old shot time blocks shooting after the clock reset
            player.reset_speed()
            survival_time = 0
            game_over = False
            level_complete = False
            music.play()  # The song starts again from the beginning
            selecting_players = True  # Go back to the players screen; the timers are reset when the level is chosen

    if not selecting_players and not selecting_level and not game_over and not paused:
        game_time += dt  # Advance the game clock only while playing
        background.update()  # Challenge 23: the background moves (and stops when paused and on game over)

        # Survival timer: only updated while playing, so it freezes when paused and on game over
        survival_time = game_time // 1000

        # Increasing difficulty: every POINTS_PER_DIFFICULTY_LEVEL points the delay goes down, to a minimum
        difficulty_level = score // POINTS_PER_DIFFICULTY_LEVEL
        spawn_delay = max(MIN_SPAWN_OBSTACLE_DELAY, level["spawn_delay"] - difficulty_level * SPAWN_DELAY_DECREASE)  # Challenge 24: start from the level's delay

        # OBSTACLE spawning logic
        if game_time - last_obstacle_spawn_time > spawn_delay:
            obstacles.append(Obstacle(speed_range=level["meteor_speed"]))  # Challenge 24: speed depending on the level
            last_obstacle_spawn_time = game_time

        # POWER-UP spawning logic
        if game_time - last_powerup_spawn_time > POWERUP_SPAWN_DELAY:
            powerups.append(PowerUp())
            last_powerup_spawn_time = game_time

        # Challenge 22: an enemy ship appears every so often, up to the maximum
        if game_time - last_enemy_spawn_time > level["enemy_spawn_delay"] and len(enemies) < ENEMY_MAX_COUNT:  # Challenge 24: depending on the level
            enemies.append(Enemy(game_time, level["enemy_shoot_delay"]))
            last_enemy_spawn_time = game_time

        # Players who still have lives
        alive_players = [p for p in active_players if p.is_alive()]

        # Remove the temporary effects that have expired
        for alive_player in alive_players:
            alive_player.update_effects(game_time)

        # Move the power-ups and give their effect to the first player who touches them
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

        # Update the position of each obstacle
        for obstacle in obstacles:
            obstacle.move()
            # A hit costs one life; the invulnerability time stops several lives being lost at once
            for alive_player in alive_players:
                if precise_collision(alive_player, obstacle):  # Challenge 20: precise collision
                    if alive_player.take_hit(game_time):
                        play_sound(DAMAGE_SOUND)  # Challenge 19: damage sound (only if a life is really lost)

        # Challenge 22: enemy ships move, shoot and damage any player who crashes into them
        for enemy in enemies:
            enemy.move()
            enemy_bullet = enemy.shoot(game_time)
            if enemy_bullet:
                enemy_bullets.append(enemy_bullet)
            for alive_player in alive_players:
                if precise_collision(alive_player, enemy) and alive_player.take_hit(game_time):
                    play_sound(DAMAGE_SOUND)

        # Challenge 22: enemy shots move down and take a life from the player they hit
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

        # Challenge 18: each living player shoots while holding their shoot key
        keys = pygame.key.get_pressed()
        shooters = [(player, pygame.K_SPACE)]  # Player 1 shoots with SPACE
        if num_players == 2:
            shooters.append((player2, pygame.K_LSHIFT))  # Player 2 shoots with left SHIFT
        for shooter, shoot_key in shooters:
            if shooter.is_alive() and keys[shoot_key]:
                new_bullet = shooter.shoot(game_time)
                if new_bullet:
                    bullets.append(new_bullet)
                    play_sound(SHOOT_SOUND)  # Challenge 19: shooting sound

        # Challenge 18: move the shots and destroy the meteor they hit (extra points)
        remaining_bullets = []
        for bullet in bullets:
            bullet.move()
            hit_obstacle = None
            for obstacle in obstacles:
                if precise_collision(bullet, obstacle):  # Challenge 20: precise collision
                    hit_obstacle = obstacle
                    break
            # Challenge 22: if it has not hit any meteor, check if it hits an enemy ship
            hit_enemy = None
            if not hit_obstacle:
                for enemy in enemies:
                    if precise_collision(bullet, enemy):
                        hit_enemy = enemy
                        break
            if hit_enemy:
                if hit_enemy.take_hit():  # True if the ship has no lives left
                    enemies.remove(hit_enemy)
                    play_sound(EXPLOSION_SOUND)
                    score += ENEMY_POINTS
                    high_score = max(high_score, score)
            elif hit_obstacle:
                obstacles.remove(hit_obstacle)  # The destroyed meteor disappears
                obstacles.extend(hit_obstacle.split())  # Challenge 21: if it was big, two fragments appear in its place
                play_sound(EXPLOSION_SOUND)  # Challenge 19: explosion sound
                score += METEOR_POINTS
                high_score = max(high_score, score)
            elif not bullet.is_off_screen():
                remaining_bullets.append(bullet)  # The shot keeps going
        bullets = remaining_bullets

        # The game ends when all active players run out of lives
        if not any(p.is_alive() for p in active_players):
            game_over = True
            music.stop()  # The music fades out when you lose
            entering_name = True  # Ask for the player's name before allowing a restart
            player_name = ""

        # Challenge 25: if the players survive LEVEL_DURATION, the level is finished
        elif game_time >= LEVEL_DURATION:
            game_over = True  # Stop the game just like a game over
            music.stop()  # The music fades out at the end of the level
            level_complete = True
            entering_name = True  # The score is saved too
            player_name = ""
            play_sound(LEVEL_COMPLETE_SOUND)
            # Challenge 27: if it was the last unlocked level (and not the last level of the game), unlock the next one
            next_level = current_level + 2  # current_level starts at 0, so the next level is current_level + 2
            if next_level > unlocked_level and next_level <= len(LEVELS):
                unlocked_level = next_level
                save_unlocked_level(unlocked_level)

        # Remove the obstacles that have left the screen
        visible_obstacles = []
        for obstacle in obstacles:
            if not obstacle.is_off_screen():
                visible_obstacles.append(obstacle)
            else :
                score += 1  # Add one point for each obstacle that leaves the screen
                high_score = max(high_score, score)  # Update the high score if it has been beaten
        obstacles = visible_obstacles


        # Update the position of the players who are still alive
        if player.is_alive():
            player.moveArrows()
        if num_players == 2 and player2.is_alive():
            player2.moveWASD()  # Update the position of the second player

    background.draw(screen)  # Challenge 17: draw the background image

    # Number of players selection screen
    if selecting_players:
        title_text = font.render("Number of players?", True, (255, 255, 255))
        options_text = font.render("Press 1 or 2", True, (255, 255, 255))
        screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, HEIGHT // 2 - title_text.get_height()))
        screen.blit(options_text, (WIDTH // 2 - options_text.get_width() // 2, HEIGHT // 2 + 10))

        # Best saved scores, from highest to lowest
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
        continue  # Do not draw the game until the players are chosen

    # Challenge 26: level selection menu
    if selecting_level:
        title_text = font.render("Choose a level", True, (255, 255, 255))
        screen.blit(title_text, (WIDTH // 2 - title_text.get_width() // 2, 150))
        for number, each_level in enumerate(LEVELS, start=1):
            # Challenge 27: locked levels are shown in grey with a warning
            if number <= unlocked_level:
                option_text = font.render(f"{number}. {each_level['name']}", True, (255, 215, 0))
            else:
                option_text = font.render(f"{number}. {each_level['name']}  (locked)", True, (120, 120, 120))
            screen.blit(option_text, (WIDTH // 2 - option_text.get_width() // 2, 180 + number * 50))
        hint_text = small_font.render("Press 1" if unlocked_level == 1 else f"Press 1 to {unlocked_level}", True, (200, 200, 200))
        screen.blit(hint_text, (WIDTH // 2 - hint_text.get_width() // 2, 200 + (len(LEVELS) + 1) * 50))
        pygame.display.flip()
        continue  # Do not draw the game until the level is chosen

    for active_player in active_players:
        if active_player.is_alive():
            active_player.draw(screen, game_time)  # Draw each player who is still alive

    for obstacle in obstacles:
        obstacle.draw(screen)  # Draw each obstacle

    for powerup in powerups:
        powerup.draw(screen, small_font)  # Draw each power-up

    for bullet in bullets:
        bullet.draw(screen)  # Challenge 18: draw each shot

    for enemy in enemies:
        enemy.draw(screen)  # Challenge 22: draw each enemy ship

    for enemy_bullet in enemy_bullets:
        enemy_bullet.draw(screen)  # Challenge 22: draw each enemy shot

    # Display the score

    score_text = font.render(f"Score: {score}    High Score: {high_score}", True, (255, 255, 255))
    screen.blit(score_text, (10, 10))

    # Display the survival time
    # Challenge 25: also show how long is left to finish the level, in minutes and seconds
    seconds_left = max(0, (LEVEL_DURATION - game_time) // 1000)
    time_text = font.render(f"Time: {survival_time}s   Left: {seconds_left // 60}:{seconds_left % 60:02d}", True, (255, 255, 255))
    screen.blit(time_text, (10, 40))

    # Challenge 24: show the level at the top right
    level_text = font.render(level["name"], True, (255, 215, 0))
    screen.blit(level_text, (WIDTH - level_text.get_width() - 10, 10))

    # Display player 1's speed
    speed_text = font.render(f"Speed: {player.current_speed()}", True, (255, 255, 255))
    screen.blit(speed_text, (10, 70))

    # Display the lives of each active player, in the player's colour
    lives_y = 100
    for index, active_player in enumerate(active_players, start=1):
        lives_text = font.render(f"P{index} Lives: {active_player.lives}", True, active_player.color)
        screen.blit(lives_text, (10, lives_y))
        # Display next to the lives the seconds left for each active temporary effect
        effects = []
        if active_player.speed_boost:
            effects.append(f"SPEED {(active_player.speed_boost_until - game_time) // 1000 + 1}s")
        if active_player.has_shield(game_time):
            effects.append(f"SHIELD {(active_player.shield_until - game_time) // 1000 + 1}s")
        if effects:
            effects_text = small_font.render("  ".join(effects), True, active_player.color)
            screen.blit(effects_text, (lives_text.get_width() + 25, lives_y + 4))
        lives_y += 30

    # Display the game over message if the game is over
    if game_over:
        if level_complete:
            game_over_text = font.render("LEVEL COMPLETE!", True, (0, 230, 120))  # Challenge 25
        else:
            game_over_text = font.render("Game Over", True, (255, 0, 0))
        screen.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - game_over_text.get_height() // 2))
        if entering_name:
            # Box to type the name with a blinking cursor
            cursor = "_" if (pygame.time.get_ticks() // 500) % 2 == 0 else " "
            name_text = font.render(f"Enter your name: {player_name}{cursor}", True, (255, 255, 255))
            screen.blit(name_text, (WIDTH // 2 - name_text.get_width() // 2, HEIGHT // 2 + game_over_text.get_height()))
            hint_text = small_font.render("Press ENTER to save", True, (200, 200, 200))
            screen.blit(hint_text, (WIDTH // 2 - hint_text.get_width() // 2, HEIGHT // 2 + game_over_text.get_height() + 40))
        else:
            restart_text = font.render("Press R to restart", True, (255, 255, 255))
            screen.blit(restart_text, (WIDTH // 2 - restart_text.get_width() // 2, HEIGHT // 2 + game_over_text.get_height()))

    # Display the pause message if the game is paused
    if paused:
        pause_text = font.render("PAUSE", True, (255, 255, 255))
        screen.blit(pause_text, (WIDTH // 2 - pause_text.get_width() // 2, HEIGHT // 2 - pause_text.get_height() // 2))

    pygame.display.flip()

# Quit Pygame
pygame.quit()
