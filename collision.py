def precise_collision(first, second):
    """Challenge 20: return True if the visible pixels of two objects touch, not just their rectangles.

    Both objects need a rect attribute and a mask attribute (pygame.mask.Mask)."""
    # Quick check: if the rectangles do not even touch, they cannot collide
    if not first.rect.colliderect(second.rect):
        return False
    # Distance between the top-left corners of the two objects
    offset = (second.rect.x - first.rect.x, second.rect.y - first.rect.y)
    # overlap() returns the first pixel where both masks match, or None if they do not
    return first.mask.overlap(second.mask, offset) is not None
