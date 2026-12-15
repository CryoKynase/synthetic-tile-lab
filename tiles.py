def tiles_needed(width: int, height: int, side: int) -> int:
    """Count square tiles covering a nonnegative rectangle with positive tile side."""
    columns = (width + side - 1) // side
    rows = (height + side - 1) // side
    return columns * rows
