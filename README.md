# SpaceInvaders_PyGame

Juego arcade 2D de naves desarrollado en Python con [Pygame](https://www.pygame.org/). Hay que esquivar y destruir meteoritos y naves enemigas y aguantar 1 minuto y 30 segundos para superar cada uno de los 4 niveles.

## Gameplay

<!-- Sustituye esta línea por el vídeo: en GitHub, edita el README y arrastra aquí el archivo .mp4 -->
VIDEO_AQUI

## Características

- Ventana de 800×600 a 60 FPS, con **fondo del espacio en movimiento**.
- **Menú inicial**: se elige **1 o 2 jugadores** y después el **nivel**.
- **4 niveles** con fondo y dificultad propios. Cada nivel se supera **aguantando 1:30** y desbloquea el siguiente; el progreso se guarda en `progress.txt`.
- Hasta **dos jugadores** en el mismo teclado, con naves dibujadas con sprites:
  - Jugador 1 (rojo): se mueve con las **flechas** y dispara con **ESPACIO**.
  - Jugador 2 (verde): se mueve con **W A S D** (más lento) y dispara con **SHIFT izquierdo**.
- **Meteoritos** que caen girando, con tamaño, imagen y velocidad aleatorios. Los grandes **se parten en dos** al dispararles.
- **Naves enemigas** que patrullan de lado a lado y **disparan** láseres.
- **Colisiones precisas** píxel a píxel con máscaras.
- **Sonidos** de disparo, explosión, daño y nivel superado.
- **Puntuación**: +1 por meteorito esquivado, +5 por meteorito destruido y +15 por nave enemiga destruida.
- **Pausa** con la tecla ESC.
- **Tiempo de supervivencia** y tiempo que falta para terminar el nivel.
- **Dificultad progresiva**: cada 10 puntos los meteoritos aparecen 50 ms antes (mínimo 150 ms).
- **Velocidad ajustable** del jugador 1 con + y − (entre 2 y 12).
- **Sistema de vidas**: 3 vidas por jugador y 2 s de invulnerabilidad (parpadeo) tras cada impacto.
- **Power-ups** cada 8 s: velocidad temporal, vida extra o escudo.
- **Ranking guardado en `scores.txt`**: al terminar se pide el nombre y la pantalla inicial muestra el TOP 5.
- **Reinicio** con la tecla R al terminar la partida.
- Configuración centralizada en `config.py`.

## Estructura

| Archivo         | Descripción                                                        |
|-----------------|--------------------------------------------------------------------|
| `main.py`       | Inicialización, menús, bucle principal, colisiones y marcador.     |
| `config.py`     | Constantes del juego y ajustes de cada nivel.                      |
| `assets.py`     | Búsqueda y carga de imágenes de la carpeta `assets/`.              |
| `background.py` | Clase `Background`: fondo en mosaico que se desplaza.              |
| `player.py`     | Clase `Player`: movimiento, disparo, vidas y efectos.              |
| `bullet.py`     | Clase `Bullet`: disparos del jugador y de los enemigos.            |
| `obstacle.py`   | Clase `Obstacle`: meteoritos que giran y se parten.                |
| `enemy.py`      | Clase `Enemy`: naves enemigas que patrullan y disparan.            |
| `powerup.py`    | Clase `PowerUp`: objetos especiales y sus efectos.                 |
| `collision.py`  | Colisiones precisas píxel a píxel con máscaras.                    |
| `sounds.py`     | Carga y reproducción de los efectos de sonido.                     |
| `scores.py`     | Lectura y guardado de récords en `scores.txt`.                     |
| `progress.py`   | Lectura y guardado de los niveles desbloqueados en `progress.txt`. |

## Requisitos e instalación

- Python 3.8+
- Pygame (en Windows, si `pip install pygame` da error, se usa **pygame-ce**)

```powershell
py -m pip install pygame-ce
py .\main.py
```

## Controles

| Acción                       | Jugador 1        | Jugador 2      |
|------------------------------|------------------|----------------|
| Mover arriba/abajo           | ↑ / ↓            | W / S          |
| Mover izquierda/derecha      | ← / →            | A / D          |
| Disparar                     | ESPACIO          | SHIFT izquierdo |
| Pausar / continuar           | ESC              | ESC            |
| Velocidad + / −              | + / −            | —              |
| Elegir jugadores (inicio)    | 1 / 2            | —              |
| Elegir nivel (menú)          | 1 a 4            | —              |
| Escribir nombre (fin)        | Teclado + ENTER  | —              |
| Reiniciar (al terminar)      | R                | R              |
| Salir                        | Cerrar ventana   |                |

## Retos

### Reto 1 — Límites de pantalla

Los dos jugadores ya no pueden salir de la ventana por ninguno de los cuatro lados.

- Se añadió el método `Player.keep_inside_screen()`, que usa `self.rect.clamp_ip(pygame.Rect(0, 0, WIDTH, HEIGHT))` para recolocar el rectángulo del jugador dentro de la pantalla.
- Se llama al final de `moveArrows()` y de `moveWASD()`, así que funciona para ambos jugadores.

### Reto 2 — Tamaños aleatorios

Cada obstáculo tiene ahora un tamaño aleatorio entre 20 y 70 píxeles.

- Se añadieron las constantes `OBSTACLE_MIN_SIZE` y `OBSTACLE_MAX_SIZE` en `config.py`.
- En `Obstacle.__init__()` el tamaño se calcula con `random.randint(OBSTACLE_MIN_SIZE, OBSTACLE_MAX_SIZE)`.
- La posición horizontal se sigue eligiendo con `random.randint(0, WIDTH - size)`, que usa el tamaño real del obstáculo, así que siempre aparece completamente dentro del ancho de la ventana.

### Reto 3 — Colisión del segundo jugador

La partida termina ahora cuando un obstáculo golpea a **cualquiera** de los dos jugadores.

- En el bucle de actualización de obstáculos de `main.py`, la condición de colisión pasa a ser `player.rect.colliderect(obstacle.rect) or player2.rect.colliderect(obstacle.rect)`.
- Se actualizó la lista de características para reflejar el nuevo comportamiento.

### Reto 4 — Pausar el juego

Al pulsar **ESC** el juego se detiene y aparece el mensaje **PAUSE** en el centro de la pantalla. Al pulsar ESC de nuevo, continúa.

- Nueva variable `paused` en `main.py`, que se alterna en el evento `KEYDOWN` con `pygame.K_ESCAPE` (solo si la partida no ha terminado).
- La lógica de actualización solo se ejecuta si `not game_over and not paused`, por lo que durante la pausa los jugadores no se mueven, los obstáculos no caen y no aparecen nuevos.
- Se guarda el instante de inicio de la pausa (`pause_start_time`) y, al reanudar, se suma el tiempo pausado a `last_obstacle_spawn_time`. Así el temporizador de aparición no "cuenta" el tiempo en pausa y no surge un obstáculo justo al continuar.
- El mensaje se dibuja tras el resto de elementos, de modo que el jugador sigue viendo la escena congelada.

### Reto 5 — Reiniciar la partida

Cuando aparece **Game Over**, se muestra el aviso *Press R to restart*. Al pulsar **R** empieza una nueva partida sin cerrar el programa (desde el Reto 10, pasando antes por la pantalla de selección de jugadores).

- `Player` guarda su posición inicial en `self.start_position` y tiene un nuevo método `reset_position()` que la restaura con `self.rect.topleft = self.start_position`.
- En `main.py`, el evento `KEYDOWN` con `pygame.K_r` (solo si `game_over` es verdadero):
  - pone la puntuación a cero,
  - vacía la lista de obstáculos,
  - devuelve a los dos jugadores a su posición inicial,
  - reinicia el temporizador de aparición de obstáculos,
  - y vuelve a poner `game_over = False`.

### Reto 6 — Tiempo de supervivencia

Debajo de la puntuación se muestra `Time: Ns`, los segundos que llevan sobreviviendo los jugadores.

- Nueva variable `game_start_time`, con el instante (`pygame.time.get_ticks()`) en que empezó la partida.
- `survival_time = (current_time - game_start_time) // 1000` se calcula **solo dentro del bloque de actualización** (`not game_over and not paused`), así que el valor mostrado se congela automáticamente en Game Over.
- Al salir de la pausa, el tiempo pausado se suma también a `game_start_time`, de modo que el contador continúa donde se quedó en lugar de saltar.
- Al reiniciar con R, `game_start_time` vuelve al instante actual y `survival_time` a cero.

### Reto 7 — Dificultad progresiva

Cada 10 puntos los obstáculos aparecen con más frecuencia: el intervalo de aparición se reduce 50 ms por nivel, sin bajar nunca de 150 ms.

| Puntos  | Intervalo |
|---------|-----------|
| 0–9     | 500 ms    |
| 10–19   | 450 ms    |
| 20–29   | 400 ms    |
| …       | …         |
| 70 o más| 150 ms    |

- Nuevas constantes en `config.py`: `POINTS_PER_DIFFICULTY_LEVEL = 10`, `SPAWN_DELAY_DECREASE = 50` y `MIN_SPAWN_OBSTACLE_DELAY = 150`.
- En cada fotograma, `main.py` calcula:
  - `difficulty_level = score // POINTS_PER_DIFFICULTY_LEVEL`
  - `spawn_delay = max(MIN_SPAWN_OBSTACLE_DELAY, SPAWN_OBSTACLE_DELAY - difficulty_level * SPAWN_DELAY_DECREASE)`
- `max()` garantiza el límite inferior de 150 ms.
- Como el intervalo se deriva directamente de la puntuación, al reiniciar con R (puntuación a cero) la dificultad vuelve sola al nivel inicial.

### Reto 8 — Cambiar velocidad

El jugador 1 aumenta su velocidad con **+** y la reduce con **−**, siempre entre 2 y 12. La velocidad actual se muestra en pantalla como `Speed: N`.

- Nuevas constantes en `config.py`: `PLAYER_MIN_SPEED = 2`, `PLAYER_MAX_SPEED = 12` y `PLAYER_SPEED_STEP = 1`.
- Nuevo método `Player.change_speed(amount)`, que limita el resultado con `max(PLAYER_MIN_SPEED, min(PLAYER_MAX_SPEED, self.speed + amount))`.
- En `main.py` se usa el evento `KEYDOWN`, que se dispara **una sola vez por pulsación** (a diferencia de `key.get_pressed()`, que seguiría sumando mientras la tecla esté mantenida).
- Se aceptan `K_PLUS`/`K_MINUS`, las teclas del teclado numérico (`K_KP_PLUS`/`K_KP_MINUS`) y también el carácter escrito (`event.unicode`), para que funcione con distintas distribuciones de teclado.
- Solo se puede cambiar mientras se juega (no en pausa ni en Game Over).
- Al reiniciar con R, `Player.reset_speed()` devuelve al jugador su velocidad inicial.

### Reto 9 — Récord de puntuación

Junto a la puntuación actual se muestra el récord: `Score: N    High Score: M`.

- Nueva variable `high_score` en `main.py`, inicializada a cero al arrancar el programa.
- Cada vez que la puntuación sube, se actualiza con `high_score = max(high_score, score)`.
- El reinicio con R pone `score` a cero pero **no** toca `high_score`, así que el récord se conserva entre partidas.
- El récord vive en memoria: se pierde al cerrar el programa.

### Reto 10 — Elegir número de jugadores al empezar

Al arrancar, el juego muestra la pantalla *Number of players? — Press 1 or 2*. Solo se aceptan las teclas **1** y **2**; según la elección aparecen uno o dos jugadores.

- Nuevas variables en `main.py`:
  - `selecting_players`: indica si estamos en la pantalla de selección.
  - `num_players`: número de jugadores elegido.
  - `active_players`: lista con los jugadores que participan (`[player]` o `[player, player2]`).
- Mientras `selecting_players` es verdadero, solo se procesan las teclas 1/2 (se comprueba `event.unicode`, así funcionan tanto la fila de números como el teclado numérico). No funcionan la pausa ni el cambio de velocidad.
- Al elegir, se ponen en marcha los temporizadores de aparición y de supervivencia, para que el tiempo pasado en el menú no cuente.
- Las colisiones, el dibujado y el reinicio recorren `active_players`, y `player2.moveWASD()` solo se llama si hay dos jugadores. Así, en modo de un jugador, el jugador 2 ni se ve ni puede chocar.
- La pantalla de selección hace `continue` tras dibujarse, de modo que no se muestra el HUD hasta que empieza la partida.
- Al reiniciar con R se vuelve a la pantalla de selección, de modo que se puede cambiar el número de jugadores en cada partida.

### Reto 11 — Sistema de vidas

Cada jugador empieza con **3 vidas**. Un impacto le quita una vida en lugar de terminar la partida, y después tiene **2 segundos de invulnerabilidad** (el jugador parpadea) para no perder varias vidas con la misma colisión. La partida termina cuando **todos** los jugadores activos se quedan sin vidas; el jugador que se queda sin vidas desaparece mientras el otro sigue jugando.

- Nuevas constantes en `config.py`: `PLAYER_LIVES = 3`, `INVULNERABILITY_TIME = 2000` y `BLINK_INTERVAL = 100`.
- Nuevos atributos y métodos en `Player`:
  - `lives` e `invulnerable_until` (instante de juego hasta el que no recibe daño).
  - `is_alive()`, `is_invulnerable(now)`, `take_hit(now)` (resta una vida solo si no es invulnerable) y `reset_lives()`.
  - `draw(surface, now)` se salta el dibujado en intervalos alternos mientras es invulnerable, creando el parpadeo.
- En `main.py`, solo los jugadores vivos se mueven, se dibujan y pueden chocar. El marcador muestra `P1 Lives` / `P2 Lives` en el color de cada jugador.
- **Reloj de juego (`game_time`)**: se sustituye `pygame.time.get_ticks()` por un contador propio que suma el `dt` de `clock.tick(FPS)` **solo mientras se está jugando**. Así la invulnerabilidad, la aparición de obstáculos y el tiempo de supervivencia se detienen solos en pausa, menú y Game Over, y ya no hace falta desplazar cada temporizador al reanudar (simplifica lo hecho en los retos 4 y 6).
- Al reiniciar con R se restauran las vidas de ambos jugadores.

### Reto 12 — Objetos especiales (power-ups)

Cada 8 segundos de juego cae un objeto especial (un círculo con una letra, para distinguirlo de los obstáculos cuadrados). El primer jugador vivo que lo toca recibe su efecto:

| Objeto | Color    | Efecto                                                          |
|--------|----------|-----------------------------------------------------------------|
| **S**  | Amarillo | +4 de velocidad durante 5 s.                                    |
| **L**  | Verde    | Recupera una vida (máximo 5).                                   |
| **I**  | Lila     | Escudo: invulnerable durante 5 s (contorno blanco alrededor).   |

- Nueva clase `PowerUp` en el archivo independiente `powerup.py`, con `move()`, `is_off_screen()`, `draw()` y `apply(player, now)`, que aplica el efecto según su tipo (`SPEED`, `LIFE` o `SHIELD`, elegido al azar).
- Nuevas constantes en `config.py`: `POWERUP_SPAWN_DELAY`, `POWERUP_SIZE`, `POWERUP_FALL_SPEED`, `POWERUP_DURATION`, `SPEED_BOOST_AMOUNT` y `PLAYER_MAX_LIVES`.
- Cambios en `Player`:
  - `current_speed()` = velocidad base + `speed_boost`; el movimiento usa ahora esta velocidad.
  - `activate_speed_boost(now)`, `activate_shield(now)`, `add_life()` y `reset_effects()`.
  - `is_invulnerable(now)` también tiene en cuenta el escudo (`has_shield(now)`).
- **Los efectos temporales desaparecen solos**: cada fotograma se llama a `update_effects(game_time)`, que elimina el aumento de velocidad cuando pasa su duración; el escudo se compara directamente con `shield_until`. Como usan `game_time`, el tiempo de los efectos no corre durante la pausa.
- El marcador muestra junto a las vidas los segundos que quedan de cada efecto (`SPEED 3s`, `SHIELD 2s`), y `Speed:` muestra la velocidad real incluyendo el aumento.
- Al reiniciar se eliminan los power-ups de la pantalla y los efectos de los jugadores.

### Reto 13 — Guardar récords en fichero

Los récords se guardan en el archivo `scores.txt`. Al terminar cada partida se pide el nombre del jugador con una entrada de texto hecha en Pygame, y la pantalla inicial muestra las **5 mejores puntuaciones** de mayor a menor.

- Nuevo módulo `scores.py`:
  - `load_scores()` lee el fichero (una línea `nombre;puntos` por partida), ignora líneas mal formadas y devuelve la lista ordenada de mayor a menor con `sort(key=..., reverse=True)`.
  - `top_scores()` devuelve las 5 primeras.
  - `save_score(name, score)` añade una línea al final del fichero (modo `"a"`).
  - La ruta se calcula a partir de la carpeta de `scores.py`, así el fichero se encuentra aunque el juego se lance desde otra carpeta.
- Nuevas constantes en `config.py`: `SCORES_FILE`, `TOP_SCORES_COUNT`, `MAX_NAME_LENGTH` y `DEFAULT_PLAYER_NAME`.
- **Entrada de texto en Pygame** (estado `entering_name` en `main.py`):
  - Cada `KEYDOWN` añade `event.unicode` al nombre (máximo 12 caracteres; el `;` no se admite porque separa nombre y puntos en el fichero).
  - BACKSPACE borra el último carácter y ENTER guarda la puntuación. Si el nombre está vacío se guarda como `Player`.
  - Se dibuja un cursor parpadeante. Mientras se escribe, la tecla R escribe una "r" en lugar de reiniciar; el aviso *Press R to restart* aparece tras guardar.
- Al iniciar el juego se lee el fichero y la pantalla de selección de jugadores muestra el **TOP 5**. Tras guardar se vuelve a leer, así que la nueva puntuación aparece en el ranking al volver a esa pantalla.
- El **High Score** del Reto 9 se inicializa ahora con la mejor puntuación del fichero, de modo que se conserva también entre ejecuciones.
- `scores.txt` se añade a `.gitignore`, ya que son datos locales de cada equipo.

### Reto 14 — Sprite del jugador

Las naves de los jugadores dejan de ser cuadrados de color y se dibujan con imágenes del paquete **Space Shooter Remastered de Kenney** (licencia CC0, ver `assets/license.txt`), guardado en la carpeta `assets/`.

- Nuevo módulo `assets.py`:
  - `find_image(filename)` busca el archivo por su nombre en `assets/` y todas sus subcarpetas con `os.walk()`, así en `config.py` basta con poner el nombre.
  - `load_image(filename, width)` carga la imagen con `convert_alpha()` (para mantener la transparencia) y, si se indica `width`, la escala a ese ancho sin deformarla.
  - Las imágenes cargadas se guardan en una caché, de modo que cada archivo se lee del disco una sola vez.
- Nuevas constantes en `config.py`: `PLAYER_IMAGE` (nave roja del jugador 1), `PLAYER_IMAGE2` (nave verde del jugador 2) y `PLAYER_WIDTH` (60 px).
- `Player` recibe `image_name`, su `rect` toma el tamaño de la imagen y `draw()` usa `surface.blit()`. El parpadeo y el contorno del escudo funcionan igual.

### Reto 15 — Meteoritos

Los obstáculos pasan a ser meteoritos.

- Nueva constante `METEOR_IMAGES` en `config.py` con 6 meteoritos marrones de distintos tamaños.
- Cada `Obstacle` elige una imagen al azar con `random.choice()` y la carga con `load_image()` usando como ancho su tamaño aleatorio (Reto 2).
- El `rect` toma el tamaño de la imagen y empieza justo encima de la pantalla con `bottomleft=(x, 0)`.

### Reto 16 — Iconos de los power-ups

Los power-ups muestran un icono de su efecto en lugar de un círculo con una letra.

| Objeto  | Imagen                   | Efecto                         |
|---------|--------------------------|--------------------------------|
| Speed   | `powerupYellow_bolt.png` | +4 de velocidad durante 5 s.   |
| Life    | `pill_green.png`         | Recupera una vida (máximo 5).  |
| Shield  | `powerupBlue_shield.png` | Escudo durante 5 s.            |

- Nuevas constantes en `config.py`: `SPEED_POWERUP_IMAGE`, `LIFE_POWERUP_IMAGE` y `SHIELD_POWERUP_IMAGE`.
- `PowerUp` tiene el diccionario `IMAGES`, que asocia cada tipo con su imagen, y `draw()` dibuja el icono con `surface.blit()`.

### Reto 17 — Fondo del juego

El fondo negro se sustituye por una imagen del espacio.

- Nueva constante `BACKGROUND_IMAGE` en `config.py` (`darkPurple.png`, del paquete de Kenney).
- Nueva clase `Background` en `background.py`:
  - Carga la imagen con `load_image()` (Reto 14). La imagen es pequeña (256×256), así que se repite en mosaico.
  - `draw()` recorre la ventana con dos bucles `for` (columnas y filas) y dibuja la imagen en cada hueco con `blit()` hasta cubrirla entera.
- En `main.py`, `screen.fill(BACKGROUND_COLOR)` se cambia por `background.draw(screen)`, así el fondo se ve en todas las pantallas.

### Reto 18 — Disparar y destruir meteoritos

Los jugadores pueden disparar láseres. Si un láser toca un meteorito, el meteorito se destruye y se ganan **5 puntos extra**.

| Jugador   | Tecla de disparo |
|-----------|------------------|
| Jugador 1 | ESPACIO          |
| Jugador 2 | SHIFT izquierdo  |

- Nuevas constantes en `config.py`: `BULLET_IMAGE` (`laserBlue01.png`), `BULLET_SPEED` (−10, negativo porque sube), `SHOOT_COOLDOWN` (300 ms entre disparos) y `METEOR_POINTS` (5).
- Nueva clase `Bullet` en `bullet.py`: un disparo con imagen que se mueve en vertical con `move()` y sabe si ha salido de la pantalla con `is_off_screen()`. Sirve para disparos que suben o que bajan según el signo de `speed`.
- Nuevo método `Player.shoot(now)`: crea un `Bullet` en la punta de la nave (`rect.centerx`, `rect.top`). Guarda en `last_shot_time` cuándo disparó y no deja volver a disparar hasta que pasen `SHOOT_COOLDOWN` ms; así, manteniendo la tecla pulsada, se dispara a ráfagas sin llenar la pantalla.
- En `main.py`:
  - La lista `bullets` guarda los disparos en pantalla (se vacía al reiniciar).
  - Cada fotograma se mira con `pygame.key.get_pressed()` si la tecla de disparo está pulsada.
  - Cada disparo se mueve y se comprueba con `colliderect()` si toca algún meteorito. Si lo toca, se quitan los dos y se suman `METEOR_POINTS`; si sale de la pantalla, se borra.

### Reto 19 — Sonidos

El juego tiene efectos de sonido, sacados del paquete de Kenney (`assets/Bonus/`).

| Momento                      | Sonido               |
|------------------------------|----------------------|
| Disparar                     | `sfx_laser1.ogg`     |
| Destruir un meteorito        | `sfx_twoTone.ogg`    |
| Recibir daño (perder vida)   | `sfx_shieldDown.ogg` |

- Nuevas constantes en `config.py`: `SHOOT_SOUND`, `EXPLOSION_SOUND`, `DAMAGE_SOUND` y `SOUND_VOLUME` (0.4).
- Nuevo módulo `sounds.py` con la función `play_sound(filename)`:
  - Busca el archivo con `find_image()` de `assets.py`, que sirve para cualquier archivo de `assets/`, no solo imágenes.
  - Lo carga con `pygame.mixer.Sound()`, le pone el volumen y lo guarda en una caché para no leerlo del disco cada vez.
  - Si el ordenador no tiene audio (`pygame.mixer.get_init()` devuelve `None`), no hace nada y el juego sigue funcionando.
- En `main.py` se llama a `play_sound()` al crear un disparo, al destruir un meteorito y cuando `take_hit()` devuelve `True`. Así el sonido de daño no suena mientras el jugador es invulnerable o tiene el escudo.

### Reto 20 — Meteoritos que giran y colisiones precisas

Los meteoritos giran mientras caen y los choques se calculan con los píxeles visibles de cada imagen, no con su rectángulo. Así, si solo se tocan las esquinas transparentes de dos imágenes, no cuenta como golpe.

- Nueva constante `METEOR_MAX_ROTATION_SPEED` en `config.py` (3 grados por fotograma como máximo).
- Cambios en `Obstacle`:
  - Guarda la imagen sin girar en `original_image` y cada meteorito tiene un ángulo inicial (`angle`) y una velocidad de giro (`rotation_speed`) al azar, que puede ser negativa para girar al revés.
  - Nuevo método `rotate()`: crea la imagen girada con `pygame.transform.rotate()`. La imagen girada es más grande, así que el `rect` se recoloca con `center=` para que el meteorito no "baile". También crea su máscara con `pygame.mask.from_surface()`.
  - `move()` baja el centro (`center_y`), suma el giro al ángulo y llama a `rotate()`.
- `Player` y `Bullet` también guardan su máscara (`mask`).
- Nuevo módulo `collision.py` con `precise_collision(first, second)`:
  1. Primero mira si se tocan los rectángulos con `colliderect()`, que es muy rápido. Si no se tocan, devuelve `False`.
  2. Si se tocan, calcula la distancia entre las dos esquinas (`offset`) y usa `mask.overlap()` para ver si algún píxel visible coincide.
- En `main.py` los choques jugador-meteorito y disparo-meteorito usan `precise_collision()` en lugar de `colliderect()`.

### Reto 21 — Meteoritos que se parten

Al disparar a un meteorito grande, en lugar de desaparecer se parte en **dos trozos** más pequeños que salen hacia los lados. Los meteoritos pequeños se destruyen sin partirse. Cada meteorito o trozo destruido da los puntos del Reto 18.

- Nuevas constantes en `config.py`: `METEOR_SPLIT_MIN_SIZE` (40 px: a partir de este tamaño se parte), `FRAGMENT_SIDE_SPEED` (2 px por fotograma hacia el lado) y `METEOR_FRAGMENT_IMAGES` (imágenes de meteoritos pequeños para los trozos).
- Cambios en `Obstacle`:
  - El constructor tiene parámetros opcionales: `size`, `center`, `side_speed` e `image_name`. Si no se pasan, el meteorito aparece al azar como antes; si se pasan, se crea un trozo en ese punto.
  - Guarda su `size` y su `side_speed`. `move()` también suma `side_speed` al centro horizontal (`center_x`), así los trozos se separan.
  - Nuevo método `split()`: si el meteorito mide `METEOR_SPLIT_MIN_SIZE` o más, devuelve una lista con dos trozos de la mitad de tamaño, uno hacia la izquierda (velocidad negativa) y otro hacia la derecha. Si es pequeño, devuelve una lista vacía.
  - `is_off_screen()` también comprueba los lados, porque los trozos pueden salir por ahí.
- En `main.py`, al destruir un meteorito se añaden sus trozos a la lista con `obstacles.extend(hit_obstacle.split())`.

### Reto 22 — Naves enemigas que disparan

Cada 7 segundos aparece una nave enemiga (como mucho 3 a la vez). Baja hasta una altura al azar, patrulla de lado a lado rebotando en los bordes y dispara láseres rojos hacia abajo. Si un láser enemigo o la propia nave tocan a un jugador, este pierde una vida. Cada nave aguanta 2 disparos y al destruirla se ganan **15 puntos**.

- Nuevas constantes en `config.py`: imágenes y tamaño (`ENEMY_IMAGES`, `ENEMY_WIDTH`), movimiento (`ENEMY_SPEED`, `ENEMY_MIN_Y`, `ENEMY_MAX_Y`), resistencia (`ENEMY_LIVES`), aparición (`ENEMY_SPAWN_DELAY`, `ENEMY_MAX_COUNT`), disparo (`ENEMY_SHOOT_DELAY`, `ENEMY_BULLET_IMAGE`, `ENEMY_BULLET_SPEED`) y puntos (`ENEMY_POINTS`).
- Nueva clase `Enemy` en `enemy.py`:
  - Al crearse elige una imagen al azar, una altura de patrulla (`target_y`) y un sentido de movimiento.
  - `move()`: mientras no llega a su altura, baja; después se mueve de lado y cambia de sentido al tocar un borde.
  - `shoot(now)`: igual que el jugador, solo dispara si ha pasado `ENEMY_SHOOT_DELAY`. Reutiliza la clase `Bullet` del Reto 18 con velocidad positiva (hacia abajo) y el láser rojo. El primer disparo se retrasa un tiempo al azar para que las naves no disparen todas a la vez.
  - `take_hit()`: resta una vida y devuelve `True` cuando la nave queda destruida.
- En `main.py`:
  - Nuevas listas `enemies` y `enemy_bullets`, y el temporizador `last_enemy_spawn_time`. Todo se vacía al reiniciar.
  - Los disparos del jugador comprueban primero los meteoritos y, si no tocan ninguno, las naves enemigas.
  - Todos los choques usan `precise_collision()` (Reto 20) y el daño suena con `DAMAGE_SOUND` (Reto 19).

### Reto 23 — Fondo en movimiento

El fondo del Reto 17 baja poco a poco mientras se juega, y da la sensación de que la nave avanza por el espacio. Se para en la pausa y en el Game Over.

- Nueva constante `BACKGROUND_SCROLL_SPEED` en `config.py` (1 píxel por fotograma).
- Cambios en `Background`:
  - Nuevo atributo `offset`: cuántos píxeles ha bajado el fondo.
  - Nuevo método `update()`: suma `BACKGROUND_SCROLL_SPEED` a `offset` y usa `% tile_height` para volver a 0 al llegar al alto de una baldosa. Como la imagen se repite, ese salto no se nota y el movimiento parece infinito.
  - `draw()` empieza a dibujar las filas en `offset - tile_height`, una baldosa por encima de la ventana, para que arriba nunca quede un hueco vacío.
- En `main.py` se llama a `background.update()` dentro del bloque que solo se ejecuta mientras se juega.

### Reto 24 — Cuatro niveles

El juego tiene **4 niveles**. Cada uno tiene su propio fondo y es más difícil que el anterior: los meteoritos salen más a menudo y caen más rápido, y las naves enemigas aparecen antes y disparan más.

| Nivel   | Fondo            | Meteoritos cada | Velocidad meteoritos | Naves enemigas cada | Disparo enemigo cada |
|---------|------------------|-----------------|----------------------|---------------------|----------------------|
| Level 1 | `blue.png`       | 600 ms          | 2 – 5                | 12 s                | 2,5 s                |
| Level 2 | `purple.png`     | 500 ms          | 2 – 6                | 9 s                 | 2 s                  |
| Level 3 | `darkPurple.png` | 400 ms          | 3 – 7                | 7 s                 | 1,6 s                |
| Level 4 | `black.png`      | 300 ms          | 3 – 8                | 5 s                 | 1,2 s                |

- Nueva constante `LEVELS` en `config.py`: una lista con un diccionario por nivel. Cada diccionario guarda el nombre, el fondo y los valores de dificultad de la tabla. Para cambiar un nivel solo hay que tocar esta lista.
- En `main.py`:
  - `current_level` guarda qué nivel se juega (0 es el nivel 1, porque las listas empiezan en 0) y `level` guarda su diccionario.
  - Al empezar la partida se crea el `Background` con el fondo del nivel.
  - La dificultad progresiva del Reto 7 parte ahora del `spawn_delay` del nivel en lugar de `SPAWN_OBSTACLE_DELAY`.
  - El nombre del nivel se muestra arriba a la derecha.
- `Obstacle` recibe `speed_range` (velocidad mínima y máxima del nivel) y se lo pasa a sus trozos (Reto 21).
- `Enemy` recibe `shoot_delay`, el tiempo entre disparos del nivel.

### Reto 25 — Terminar un nivel aguantando 1:30

Si los jugadores aguantan **1 minuto y 30 segundos** sin quedarse sin vidas, el nivel se termina: la partida se para, suena un sonido, aparece **LEVEL COMPLETE!** en verde y se pide el nombre para guardar la puntuación, igual que en el Game Over.

- Nuevas constantes en `config.py`: `LEVEL_DURATION` (90000 ms) y `LEVEL_COMPLETE_SOUND` (`sfx_shieldUp.ogg`).
- En `main.py`:
  - Nueva variable `level_complete`, que distingue si la partida ha terminado por superar el nivel o por perder.
  - Se usa el reloj de partida `game_time`, que no avanza en pausa. Cuando llega a `LEVEL_DURATION` y queda algún jugador vivo, se ponen `game_over` y `level_complete` a `True`. Así se reutiliza todo lo del Game Over: se para el juego, se pide el nombre y se reinicia con R.
  - El marcador muestra el tiempo que falta en formato minutos:segundos (`seconds_left // 60` son los minutos y `seconds_left % 60` los segundos; `:02d` escribe siempre dos cifras, por ejemplo `1:05`).
  - Al superar un nivel, la siguiente partida se juega en el nivel siguiente.

### Reto 26 — Menú inicial para elegir nivel

Después de elegir el número de jugadores aparece un menú con los 4 niveles. Se elige uno con las teclas **1 a 4**. Al pulsar R tras terminar una partida se vuelve a la pantalla de jugadores y, después, a este menú.

- En `main.py`:
  - Nueva variable `selecting_level`, que vale `True` mientras se muestra el menú. Funciona igual que `selecting_players` del Reto 10: mientras es `True`, el juego no avanza y solo se dibuja el menú.
  - Al pulsar 1 o 2 en la pantalla de jugadores, en vez de empezar la partida se pasa al menú de niveles.
  - En el menú se acepta la tecla de cualquier nivel que exista. La lista de teclas válidas se crea con `range(1, len(LEVELS) + 1)`, así funcionaría igual si se añadieran más niveles en `config.py`.
  - Al elegir nivel se guarda en `current_level` (tecla − 1, porque las listas empiezan en 0), se carga su fondo y se ponen a cero los temporizadores de la partida.
  - El menú se dibuja recorriendo `LEVELS` con `enumerate(..., start=1)`, que da el número de cada opción.

### Reto 27 — Desbloquear niveles

Al principio solo se puede jugar el **nivel 1**. Cada vez que se termina un nivel (Reto 25) se desbloquea el siguiente. En el menú del Reto 26, los niveles bloqueados salen en gris con el aviso `(locked)` y sus teclas no hacen nada. El progreso se guarda en el archivo `progress.txt`, así que se conserva aunque se cierre el juego.

- Nueva constante `PROGRESS_FILE` en `config.py` (`progress.txt`).
- Nuevo módulo `progress.py`, parecido a `scores.py` (Reto 13):
  - `load_unlocked_level()` lee el número guardado en el archivo. Si el archivo no existe o está estropeado, devuelve 1. Si alguien escribe un número fuera de rango, lo deja entre 1 y el número de niveles.
  - `save_unlocked_level(level_number)` escribe ese número en el archivo.
- En `main.py`:
  - `unlocked_level` guarda el nivel más alto desbloqueado; se lee del archivo al arrancar el juego.
  - En el menú solo se aceptan las teclas de `1` a `unlocked_level`.
  - Al terminar un nivel, si el siguiente estaba bloqueado (y existe), se desbloquea y se guarda en el archivo.
- `progress.txt` se añade a `.gitignore`, igual que `scores.txt`, porque es el progreso de cada ordenador. Para volver a empezar de cero basta con borrar ese archivo.
