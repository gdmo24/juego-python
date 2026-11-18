# CLAUDE.md

## Idioma

- **Código, nombres de variables, funciones y clases: en inglés.**
- **Comentarios y docstrings: de momento, en español.**
- **Comunicación con Claude (respuestas, explicaciones y mensajes en el chat): en español.**

## Proyecto

Juego en Python con Pygame. Punto de entrada: `main.py`.

- `config.py`: constantes del juego (tamaño de ventana, FPS, colores, velocidades).
- `player.py`: clase `Player` (movimiento con flechas o WASD y dibujado).
- `obstacle.py`: clase `Obstacle` (aparición aleatoria, caída y dibujado).
- `powerup.py`: clase `PowerUp` (objetos especiales: velocidad, vida y escudo).
- `scores.py`: lectura y guardado de récords en `scores.txt` (no versionado).

## Ejecución

```bash
pip install pygame
python main.py
```

En este equipo (Windows) `pip install pygame` da error: se usa **pygame-ce** y el lanzador `py`:

```powershell
py -m pip install pygame-ce
py .\main.py
```

## Convenciones

- Seguir PEP 8 en el código nuevo.
- Las constantes configurables van en `config.py`.
- Cada clase del juego en su propio módulo.

## Flujo de trabajo: retos

- Cada reto se implementa en **un único commit**.
- Los cambios que no son retos (documentación, `TAREAS.txt`, etc.) también se commitean según se hacen, y se suben con `git push` a `origin` (`gdmo24/juego-python`). Nunca se sube nada al remoto `profesor`.
- Mantener `TAREAS.txt` al día: marcar con `[x]` lo que se termine y añadir los retos nuevos.
- Cada reto añade su propia subsección `### Reto N — <título>` en la sección `## Retos` del `README.md`, explicando qué se ha hecho y cómo.
