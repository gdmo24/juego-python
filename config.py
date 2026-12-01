# Constantes del juego
WIDTH = 800
HEIGHT = 600
FPS = 60
BACKGROUND_COLOR = (0, 0, 0)  # Fondo negro
BACKGROUND_IMAGE = "darkPurple.png"  # Reto 17: imagen que se repite como fondo del juego
BACKGROUND_SCROLL_SPEED = 1  # Reto 23: píxeles que baja el fondo en cada fotograma
PLAYER_COLOR = (60, 140, 255)  # Jugador azul
PLAYER_COLOR2 = (255, 140, 60)  # Jugador naranja
PLAYER_SPEED = 6  # Velocidad de movimiento del jugador
PLAYER_MIN_SPEED = 2  # Velocidad mínima alcanzable con la tecla -
PLAYER_MAX_SPEED = 12  # Velocidad máxima alcanzable con la tecla +
PLAYER_SPEED_STEP = 1  # Cambio de velocidad por cada pulsación
PLAYER_LIVES = 3  # Vidas con las que empieza cada jugador
INVULNERABILITY_TIME = 2000  # Milisegundos de invulnerabilidad tras recibir un golpe
BLINK_INTERVAL = 100  # Milisegundos entre parpadeos mientras es invulnerable
PLAYER_MAX_LIVES = 5  # Las vidas nunca superan este valor con los power-ups

# Disparos del jugador (Reto 18)
BULLET_IMAGE = "laserBlue01.png"  # Imagen del láser del jugador
BULLET_SPEED = -10  # Píxeles por fotograma (negativo = hacia arriba)
SHOOT_COOLDOWN = 150  # Milisegundos mínimos entre dos disparos del mismo jugador
METEOR_POINTS = 5  # Puntos extra por destruir un meteorito

# Naves enemigas (Reto 22)
ENEMY_IMAGES = ["enemyBlack1.png", "enemyBlue2.png", "enemyGreen3.png", "enemyRed4.png"]
ENEMY_WIDTH = 55  # Ancho al que se escala la nave enemiga
ENEMY_SPEED = 2  # Píxeles por fotograma al bajar y al moverse de lado
ENEMY_MIN_Y = 40  # Altura mínima a la que patrullan
ENEMY_MAX_Y = 200  # Altura máxima a la que patrullan
ENEMY_LIVES = 2  # Disparos que aguanta cada nave
ENEMY_SPAWN_DELAY = 7000  # Milisegundos de partida entre la aparición de dos naves
ENEMY_MAX_COUNT = 3  # Naves enemigas como máximo a la vez en pantalla
ENEMY_SHOOT_DELAY = 1800  # Milisegundos entre dos disparos de la misma nave
ENEMY_BULLET_IMAGE = "laserRed01.png"  # Imagen del láser enemigo
ENEMY_BULLET_SPEED = 6  # Píxeles por fotograma (positivo = hacia abajo)
ENEMY_POINTS = 15  # Puntos por destruir una nave enemiga

# Niveles (Reto 24): cada nivel tiene su fondo y su dificultad
#   background: imagen de fondo
#   spawn_delay: milisegundos entre meteoritos al empezar el nivel
#   meteor_speed: velocidad mínima y máxima de caída de los meteoritos
#   enemy_spawn_delay: milisegundos entre la aparición de dos naves enemigas
#   enemy_shoot_delay: milisegundos entre dos disparos de la misma nave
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

PROGRESS_FILE = "progress.txt"  # Reto 27: archivo donde se guarda el nivel más alto desbloqueado
LEVEL_DURATION = 90000  # Reto 25: milisegundos que hay que aguantar para terminar un nivel (1 min 30 s)

# Sonidos (Reto 19)
SHOOT_SOUND = "sfx_laser1.ogg"  # Al disparar
EXPLOSION_SOUND = "sfx_twoTone.ogg"  # Al destruir un meteorito
DAMAGE_SOUND = "sfx_shieldDown.ogg"  # Cuando un jugador pierde una vida
LEVEL_COMPLETE_SOUND = "sfx_shieldUp.ogg"  # Reto 25: al terminar un nivel
SOUND_VOLUME = 0.4  # Volumen de los efectos, de 0.0 a 1.0

# Power-ups
POWERUP_SPAWN_DELAY = 8000  # Milisegundos de partida entre power-ups
POWERUP_SIZE = 30  # Diámetro del power-up en píxeles
POWERUP_FALL_SPEED = 3  # Píxeles por fotograma
POWERUP_DURATION = 5000  # Milisegundos que duran los efectos temporales (velocidad, escudo)
SPEED_BOOST_AMOUNT = 4  # Velocidad extra que da el power-up de velocidad

OBSTACLE_MIN_SIZE = 20  # Tamaño mínimo del obstáculo en píxeles
OBSTACLE_MAX_SIZE = 70  # Tamaño máximo del obstáculo en píxeles

OBSTACLES_COLORS = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0), (255, 0, 255), (0, 255, 255)]

SPAWN_OBSTACLE_DELAY = 500  # Milisegundos

# Dificultad creciente
POINTS_PER_DIFFICULTY_LEVEL = 10  # Cada estos puntos aumenta la frecuencia de aparición
SPAWN_DELAY_DECREASE = 50  # Milisegundos que se restan al retardo de aparición por nivel
MIN_SPAWN_OBSTACLE_DELAY = 150  # El retardo de aparición nunca baja de este valor (milisegundos)

# Récords guardados
SCORES_FILE = "scores.txt"  # Archivo donde se guardan las puntuaciones
TOP_SCORES_COUNT = 5  # Cuántas puntuaciones se muestran en la pantalla de inicio
MAX_NAME_LENGTH = 12  # Número máximo de caracteres del nombre del jugador
DEFAULT_PLAYER_NAME = "Player"  # Nombre que se guarda si el jugador lo deja vacío

# Sprites de los jugadores
PLAYER_IMAGE = "playerShip3_red.png"
PLAYER_IMAGE2 = "playerShip3_green.png"
PLAYER_WIDTH = 60  # Ancho al que se escala el sprite del jugador

#Obstacle sprites

METEOR_IMAGES = ["meteorBrown_big1.png", "meteorBrown_big2.png", 
                 "meteorBrown_med1.png", "meteorBrown_med3.png", 
                 "meteorBrown_small1.png", "meteorBrown_small2.png"]


# Reto 21: meteoritos que se parten
METEOR_SPLIT_MIN_SIZE = 40  # Los meteoritos de este tamaño o más se parten en dos al dispararles
FRAGMENT_SIDE_SPEED = 2  # Píxeles por fotograma que se separan los trozos hacia los lados
METEOR_FRAGMENT_IMAGES = ["meteorBrown_small1.png", "meteorBrown_small2.png",
                          "meteorBrown_tiny1.png", "meteorBrown_tiny2.png"]

METEOR_MAX_ROTATION_SPEED = 3  # Reto 20: grados por fotograma que gira, como mucho, un meteorito

#Powerup Sprites

SPEED_POWERUP_IMAGE = "powerupYellow_bolt.png"
LIFE_POWERUP_IMAGE = "pill_green.png"
SHIELD_POWERUP_IMAGE = "powerupBlue_shield.png"
