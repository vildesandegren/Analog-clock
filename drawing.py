import pygame
import time 
import math
from settings import (
    width, height,
    center_x, center_y, radius,
    marker_color, major_w, major_inset, minor_inset, dot_r,
    background_rgb, circle_big_rgb, circle_small_rgb,
    sec_hand_rgb, min_hand_rgb, hour_hand_rgb
)

def draw_face(display):
    pygame.draw.circle(display, (circle_big_rgb), (center_x , center_y), 200, width=5) #stor sirkel
    pygame.draw.circle(display, (circle_small_rgb), (center_x, center_y,), 10) #liten sirkel i midten 

    #lines and dots marking the hours
    for h in range(12):
        angle_deg = 90 - h * 30
        angle_rad = math.radians(angle_deg)

        outer_x = center_x + (radius - 10) * math.cos(angle_rad)
        outer_y = center_y - (radius - 10) * math.sin(angle_rad)

        # lines for 12, 3, 6 and 9
        if h % 3 == 0:
            inner_x = center_x + (radius - major_inset) * math.cos(angle_rad)
            inner_y = center_y - (radius - major_inset) * math.sin(angle_rad)
            pygame.draw.line(
                display, marker_color, (inner_x, inner_y), (outer_x, outer_y), major_w
            )
        else:  #dots for the ramaining hours
            dot_x = center_x + (radius - minor_inset) * math.cos(angle_rad)
            dot_y = center_y - (radius - minor_inset) * math.sin(angle_rad)
            pygame.draw.circle(display, marker_color, (int(dot_x), int(dot_y)), dot_r)


def draw_hands(display):
   #seconds hand
    second = time.localtime().tm_sec
    angle_deg_sec = 90 - second * 6
    angle_rad_sec = math.radians(angle_deg_sec)
    end_x_sec = center_x + (radius * 0.96) * math.cos(angle_rad_sec)
    end_y_sec = center_y - (radius * 0.96) * math.sin(angle_rad_sec)
    pygame.draw.line(display, (sec_hand_rgb), (center_x, center_y), (end_x_sec, end_y_sec), 2) #sekundviser

    #minute hand
    minute = time.localtime().tm_min 
    angle_deg_min = 90 - minute * 6
    angle_rad_min = math.radians(angle_deg_min)
    end_x_min = center_x + (radius * 0.85) * math.cos(angle_rad_min)
    end_y_min = center_y - (radius * 0.85) * math.sin(angle_rad_min)
    pygame.draw.line(display, (min_hand_rgb), (center_x, center_y), (end_x_min, end_y_min), 2)

    #hour hand
    hour = time.localtime().tm_hour % 12
    angle_deg_hour = 90 - (hour * 30 + minute * 0.5)
    angle_rad_hour = math.radians(angle_deg_hour)
    end_x_hour = center_x + (radius * 0.75) * math.cos(angle_rad_hour)
    end_y_hour = center_y - (radius * 0.75) * math.sin(angle_rad_hour)
    pygame.draw.line(display, (hour_hand_rgb), (center_x, center_y), (end_x_hour, end_y_hour), 4)