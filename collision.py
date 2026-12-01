def precise_collision(first, second):
    """Reto 20: devuelve True si se tocan los píxeles visibles de dos objetos, no solo sus rectángulos.

    Los dos objetos necesitan un atributo rect y un atributo mask (pygame.mask.Mask)."""
    # Comprobación rápida: si ni siquiera se tocan los rectángulos, es imposible que choquen
    if not first.rect.colliderect(second.rect):
        return False
    # Distancia entre las esquinas superiores izquierdas de los dos objetos
    offset = (second.rect.x - first.rect.x, second.rect.y - first.rect.y)
    # overlap() devuelve el primer píxel en el que coinciden las dos máscaras, o None si no coinciden
    return first.mask.overlap(second.mask, offset) is not None
