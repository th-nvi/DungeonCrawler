import pygame

tile_size = 50

world_map = [

    "################",
    "#..............#",
    "#......##......#",
    "#..............#",
    "#....####......#",
    "#..............#",
    "#..............#",
    "################"
]

walls = []

for row_index, row in enumerate(world_map):

    for col_index, tile in enumerate(row):

        if tile == "#":

            wall = pygame.Rect(
                col_index * tile_size,
                row_index * tile_size,
                tile_size,
                tile_size
            )

            walls.append(wall)
            