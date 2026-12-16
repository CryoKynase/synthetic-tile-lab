def tiles_needed(width: int, height: int, side: int) -> int:
    """Count square tiles covering a nonnegative rectangle with positive tile side."""
    columns = (width + side - 1) // side
    rows = (height + side - 1) // side
    return columns * rows



def boxes_needed(width, height, side, pack):
    """Minimum whole boxes of tiles, for a positive integer pack size."""
    tiles = tiles_needed(width, height, side)
    return (tiles + pack - 1) // pack
