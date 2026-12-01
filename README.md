# SpaceInvaders_PyGame

Es un juego de naves hecho con Python y Pygame. Llevas una nave en la parte de abajo y tienes que esquivar o destruir los meteoritos y las naves enemigas que van saliendo. Si aguantas 1 minuto y 30 segundos, pasas el nivel. Hay 4 niveles.

## Gameplay

<!-- Sustituye esta línea por el vídeo: en GitHub, edita el README y arrastra aquí el archivo .mp4 -->
VIDEO_AQUI

## Cómo ejecutarlo

Con `pip install pygame` me daba error, así que lo instalé con:

```
py -m pip install pygame-ce
```

Para jugar entro en la carpeta del juego y escribo:

```
py .\main.py
```

## Controles

- Flechas: mueven al jugador 1.
- Espacio: dispara el jugador 1.
- W A S D: mueven al jugador 2.
- Shift izquierdo: dispara el jugador 2.
- Tecla +: el jugador 1 va más rápido.
- Tecla -: el jugador 1 va más lento.
- ESC: pausa el juego. Si la vuelves a pulsar, sigue.
- 1 o 2: al empezar, eliges cuántos jugadores sois.
- 1 a 4: en el menú, eliges el nivel.
- R: cuando termina la partida, vuelves al principio.

## Archivos

- `main.py`: el juego en sí, los menús y lo que pasa en cada momento.
- `config.py`: todos los números del juego (velocidades, tiempos, imágenes, niveles...).
- `assets.py`: busca y carga las imágenes de la carpeta `assets`.
- `background.py`: el fondo.
- `player.py`: la nave del jugador.
- `bullet.py`: los disparos.
- `obstacle.py`: los meteoritos.
- `enemy.py`: las naves enemigas.
- `powerup.py`: los objetos especiales.
- `collision.py`: los choques.
- `sounds.py`: los sonidos.
- `scores.py`: guarda las puntuaciones en `scores.txt`.
- `progress.py`: guarda los niveles desbloqueados en `progress.txt`.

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

### Reto 14 — Imagen de la nave

La nave del jugador ya no es un cuadrado, ahora es una imagen. Las imágenes son de un paquete gratuito de Kenney que está en la carpeta `assets`.

He hecho un archivo `assets.py` que busca la imagen dentro de `assets` y la carga al tamaño que le digo. En `config.py` pongo el nombre de la imagen de cada jugador: el jugador 1 es la nave roja y el jugador 2 la verde.

### Reto 15 — Meteoritos

Los obstáculos ahora son meteoritos. En `config.py` hay una lista con varias imágenes de meteoritos y cada obstáculo coge una al azar.

### Reto 16 — Iconos de los power-ups

Los power-ups ahora se ven con un icono: un rayo amarillo para la velocidad, una pastilla verde para la vida y un escudo azul para el escudo. Las imágenes también están puestas en `config.py`.

### Reto 17 — Fondo del juego

He cambiado el fondo negro por una imagen del espacio. La imagen es pequeña, así que la repito por toda la pantalla, como si fueran baldosas. Esto está en `background.py`.

### Reto 18 — Disparar y destruir meteoritos

El jugador 1 dispara con Espacio y el jugador 2 con Shift izquierdo. Si un disparo toca un meteorito, el meteorito desaparece y te dan 5 puntos más.

Los disparos están en `bullet.py`. Para que no salgan todos seguidos, entre un disparo y otro tienen que pasar 300 milisegundos.

### Reto 19 — Sonidos

He puesto sonido cuando disparas, cuando destruyes algo y cuando te quitan una vida. Los sonidos son del mismo paquete de Kenney y se cargan en `sounds.py`. Si el ordenador no tiene altavoces, el juego funciona igual.

### Reto 20 — Meteoritos que giran y choques precisos

Los meteoritos ahora giran mientras caen. Cada uno gira hacia un lado y a una velocidad distinta.

Antes, el choque se miraba con el rectángulo de cada imagen, así que a veces te daban sin tocarte. Ahora solo cuenta si se tocan las partes que se ven de verdad. Para eso uso las máscaras de Pygame, en `collision.py`.

### Reto 21 — Meteoritos que se parten

Si le disparas a un meteorito grande, se parte en dos trozos más pequeños que salen uno hacia cada lado. Si el meteorito ya es pequeño, se destruye y ya está.

### Reto 22 — Naves enemigas que disparan

Cada cierto tiempo sale una nave enemiga. Baja un poco, se mueve de un lado a otro y te dispara. Si te da un disparo o chocas con la nave, pierdes una vida. Cada nave aguanta 2 disparos y, si la destruyes, te dan 15 puntos. Las naves enemigas están en `enemy.py`.

### Reto 23 — Fondo en movimiento

El fondo ahora baja poco a poco y parece que la nave va avanzando. Cuando el juego está en pausa o has perdido, el fondo se para.

### Reto 24 — 4 niveles

He hecho 4 niveles. Cada uno tiene un fondo distinto y es más difícil que el anterior: salen más meteoritos, caen más rápido y las naves enemigas salen antes y disparan más. Los ajustes de cada nivel están en una lista en `config.py`, así que es fácil cambiarlos.

### Reto 25 — Pasar el nivel aguantando 1:30

Si aguantas 1 minuto y 30 segundos sin perder todas las vidas, pasas el nivel y sale "LEVEL COMPLETE!". Arriba se ve el tiempo que te falta. Al terminar también te pide el nombre para guardar la puntuación.

### Reto 26 — Menú para elegir nivel

Después de elegir cuántos jugadores sois, sale un menú con los 4 niveles y eliges uno con las teclas 1 a 4.

### Reto 27 — Desbloquear niveles

Al principio solo puedes jugar el nivel 1. Cuando pasas un nivel, se desbloquea el siguiente. En el menú, los niveles bloqueados salen en gris y no se pueden elegir.

El nivel desbloqueado se guarda en el archivo `progress.txt`, así no se pierde al cerrar el juego. Si lo borras, vuelves a empezar desde el nivel 1.
