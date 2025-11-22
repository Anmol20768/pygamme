import pygame

def main():
    screen_height,screen_width=500,500
    screen=pygame.display.set_mode((screen_height,screen_widt))
    pygame.display.set_caption('colour changing box')

    colour ={
        'red' : pygame.Color('red'),
        'green' : pygame.Color('green'),
        'blue' : pygame.Color('blue'),
        'pink' : pygame.Color('pink'),
        'white' : pygame.Color('white')
    }
    curret_color = pygame.Color('white')