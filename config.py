# Game constants
WIDTH = 800
HEIGHT = 600
FPS = 60
BACKGROUND_COLOR = (0, 0, 0)  # Black background
BACKGROUND_IMAGE = "darkPurple.png"  # Challenge 17: image repeated as the game background
BACKGROUND_SCROLL_SPEED = 1  # Challenge 23: pixels the background moves down each frame
PLAYER_COLOR = (60, 140, 255)  # Blue player
PLAYER_COLOR2 = (255, 140, 60)  # Orange player
PLAYER_SPEED = 6  # Player movement speed
PLAYER_MIN_SPEED = 2  # Minimum speed reachable with the - key
PLAYER_MAX_SPEED = 12  # Maximum speed reachable with the + key
PLAYER_SPEED_STEP = 1  # Speed change per key press
PLAYER_LIVES = 3  # Lives each player starts with
INVULNERABILITY_TIME = 2000  # Milliseconds of invulnerability after being hit
BLINK_INTERVAL = 100  # Milliseconds between blinks while invulnerable
PLAYER_MAX_LIVES = 5  # Lives never go above this value with power-ups

# Player shots (Challenge 18)
BULLET_IMAGE = "laserBlue01.png"  # Player laser image
BULLET_SPEED = -10  # Pixels per frame (negative = upwards)
SHOOT_COOLDOWN = 150  # Minimum milliseconds between two shots of the same player
METEOR_POINTS = 5  # Extra points for destroying a meteor

# Enemy ships (Challenge 22)
ENEMY_IMAGES = ["enemyBlack1.png", "enemyBlue2.png", "enemyGreen3.png", "enemyRed4.png"]
ENEMY_WIDTH = 55  # Width the enemy ship is scaled to
ENEMY_SPEED = 2  # Pixels per frame when moving down and sideways
ENEMY_MIN_Y = 40  # Minimum patrol height
ENEMY_MAX_Y = 200  # Maximum patrol height
ENEMY_LIVES = 2  # Shots each ship can take
ENEMY_SPAWN_DELAY = 7000  # Game milliseconds between two ships appearing
ENEMY_MAX_COUNT = 3  # Maximum number of enemy ships on screen at the same time
ENEMY_SHOOT_DELAY = 1800  # Milliseconds between two shots of the same ship
ENEMY_BULLET_IMAGE = "laserRed01.png"  # Enemy laser image
ENEMY_BULLET_SPEED = 6  # Pixels per frame (positive = downwards)
ENEMY_POINTS = 15  # Points for destroying an enemy ship

# Levels (Challenge 24): each level has its own background and difficulty
#   background: background image
#   spawn_delay: milliseconds between meteors at the start of the level
#   meteor_speed: minimum and maximum falling speed of the meteors
#   enemy_spawn_delay: milliseconds between two enemy ships appearing
#   enemy_shoot_delay: milliseconds between two shots of the same ship
LEVELS = [
    {"name": "Level 1", "background": "blue.png", "spawn_delay": 600,
     "meteor_speed": (2, 5), "enemy_spawn_delay": 12000, "enemy_shoot_delay": 2500},
    {"name": "Level 2", "background": "purple.png", "spawn_delay": 500,
     "meteor_speed": (2, 6), "enemy_spawn_delay": 9000, "enemy_shoot_delay": 2000},
    {"name": "Level 3", "background": "darkPurple.png", "spawn_delay": 400,
     "meteor_speed": (3, 7), "enemy_spawn_delay": 7000, "enemy_shoot_delay": 1600},
    {"name": "Level 4", "background": "black.png", "spawn_delay": 300,
     "meteor_speed": (3, 8), "enemy_spawn_delay": 5000, "enemy_shoot_delay": 1200},
]

PROGRESS_FILE = "progress.txt"  # Challenge 27: file where the highest unlocked level is saved
LEVEL_DURATION = 90000  # Challenge 25: milliseconds you must survive to finish a level (1 min 30 s)

# Background music
MUSIC_FILE = "space_loop.wav"  # Looping song (in assets/Music)
MUSIC_VOLUME = 0.5  # Music volume, from 0.0 to 1.0
MUSIC_FADE_TIME = 1000  # Milliseconds the music takes to fade in or out

# Sounds (Challenge 19)
SHOOT_SOUND = "sfx_laser1.ogg"  # When shooting
EXPLOSION_SOUND = "sfx_twoTone.ogg"  # When destroying a meteor
DAMAGE_SOUND = "sfx_shieldDown.ogg"  # When a player loses a life
LEVEL_COMPLETE_SOUND = "sfx_shieldUp.ogg"  # Challenge 25: when a level is finished
SOUND_VOLUME = 0.4  # Sound effects volume, from 0.0 to 1.0

# Power-ups
POWERUP_SPAWN_DELAY = 8000  # Game milliseconds between power-ups
POWERUP_SIZE = 30  # Power-up diameter in pixels
POWERUP_FALL_SPEED = 3  # Pixels per frame
POWERUP_DURATION = 5000  # Milliseconds the temporary effects last (speed, shield)
SPEED_BOOST_AMOUNT = 4  # Extra speed given by the speed power-up

OBSTACLE_MIN_SIZE = 20  # Minimum obstacle size in pixels
OBSTACLE_MAX_SIZE = 70  # Maximum obstacle size in pixels

OBSTACLES_COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255)]

SPAWN_OBSTACLE_DELAY = 500  # Milliseconds

# Increasing difficulty
POINTS_PER_DIFFICULTY_LEVEL = 10  # Every this many points the spawn rate increases
SPAWN_DELAY_DECREASE = 50  # Milliseconds subtracted from the spawn delay per level
MIN_SPAWN_OBSTACLE_DELAY = 150  # The spawn delay never goes below this value (milliseconds)

# Saved high scores
SCORES_FILE = "scores.txt"  # File where the scores are saved
TOP_SCORES_COUNT = 5  # How many scores are shown on the start screen
MAX_NAME_LENGTH = 12  # Maximum number of characters in the player name
DEFAULT_PLAYER_NAME = "Player"  # Name saved if the player leaves it empty

# Player sprites
PLAYER_IMAGE = "playerShip3_red.png"
PLAYER_IMAGE2 = "playerShip3_green.png"
PLAYER_WIDTH = 60  # Width the player sprite is scaled to

#Obstacle sprites

METEOR_IMAGES = ["meteorBrown_big1.png", "meteorBrown_big2.png", 
                 "meteorBrown_med1.png", "meteorBrown_med3.png", 
                 "meteorBrown_small1.png", "meteorBrown_small2.png"]


# Challenge 21: meteors that split
METEOR_SPLIT_MIN_SIZE = 40  # Meteors of this size or bigger split in two when shot
FRAGMENT_SIDE_SPEED = 2  # Pixels per frame the fragments move apart sideways
METEOR_FRAGMENT_IMAGES = ["meteorBrown_small1.png", "meteorBrown_small2.png",
                          "meteorBrown_tiny1.png", "meteorBrown_tiny2.png"]

METEOR_MAX_ROTATION_SPEED = 3  # Challenge 20: maximum degrees per frame a meteor rotates

#Powerup Sprites

SPEED_POWERUP_IMAGE = "powerupYellow_bolt.png"
LIFE_POWERUP_IMAGE = "pill_green.png"
SHIELD_POWERUP_IMAGE = "powerupBlue_shield.png"
