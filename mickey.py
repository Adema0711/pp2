import pygame
import time
import math
pygame.init()
screen=pygame.display.set_mode((400,300))
im=pygame.image.load('clock.png')
right=pygame.image.load('rightarm.png')
left=pygame.image.load('leftarm.png')
right = pygame.transform.scale(right, (30, 120))  
left = pygame.transform.scale(left, (60, 140))
CENTER = (200,150)
def rot_center(image, angle, cent):
    
    rotated_image = pygame.transform.rotate(image, angle)
    new_rect = rotated_image.get_rect(center = cent)

    return rotated_image, new_rect
running = True
clock=pygame.time.Clock()
while running:
    
    screen.fill((255, 255, 255))
    screen.blit(im,(0,0))
    current_time=time.localtime()
    minutes = current_time.tm_min
    seconds = current_time.tm_sec
    minute_angle = -(minutes * 6) 
    second_angle = -(seconds * 6)
    rotated_right, rect_right = rot_center(right, minute_angle, CENTER)
    rotated_left, rect_left = rot_center(left, second_angle, CENTER)

    screen.blit(rotated_right, rect_right.topleft)  
    screen.blit(rotated_left, rect_left.topleft)
    pygame.display.update()
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
pygame.quit()
    
    