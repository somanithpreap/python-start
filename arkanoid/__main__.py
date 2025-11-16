import pygame
import time

pygame.init()

'''creating the program window'''
back = (200, 255, 255) #background color
mw = pygame.display.set_mode((500, 500)) #main window
mw.fill(back)
clock = pygame.time.Clock()

'''rectangle class'''
class Area():
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        self.rect = pygame.Rect(x, y, width, height) #rectangle
        self.fill_color = color
    def color(self, new_color):
        self.fill_color = new_color
    def fill(self):
        pygame.draw.rect(mw, self.fill_color, self.rect)
    def outline(self, frame_color, thickness): #outline of an existing rectangle
        pygame.draw.rect(mw, frame_color, self.rect, thickness)     
    def collidepoint(self, x, y):
        return self.rect.collidepoint(x, y)
   
'''class picture'''
class Picture(Area):
    def __init__(self, filename, x=0, y=0, width=10, height=10):
        super().__init__(x=x, y=y, width=width, height=height, color=None)
        self.image = pygame.image.load(filename)
    def draw(self):
        mw.blit(self.image, (self.rect.x , self.rect.y))

platform = Picture('platform.png', 210, 350)
ball = Picture('ball.png', 235, 300)

monsters = []
num_monsters = 24

while True:
    platform.draw()
    ball.draw()

    for event in pygame.event.get():
        # Uncomment if running locallaly
        # if event.type == pygame.QUIT:
        #     pygame.quit()
        #     exit()
        pass

    pygame.display.update()
    clock.tick(40)

pygame.display.update()