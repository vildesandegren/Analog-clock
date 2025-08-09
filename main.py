
from settings import (
    width, height,
    center_x, center_y, radius,
    marker_color, major_w, major_inset, minor_inset, dot_r,
    background_rgb, circle_big_rgb, circle_small_rgb,
    sec_hand_rgb, min_hand_rgb, hour_hand_rgb
)
import pygame
from drawing import draw_face, draw_hands

def main():
    pygame.init()
    display = pygame.display.set_mode((width, height))
    pygame.display.set_caption("Clock")
    clock = pygame.time.Clock()

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        display.fill((background_rgb))
        
        draw_face(display)
        draw_hands(display)


        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()