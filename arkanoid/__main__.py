import pygame
import time

pygame.init()

'''creating the program window'''
background = (200, 255, 255)
window = pygame.display.set_mode((500, 500))
window.fill(background)
clock = pygame.time.Clock()

class Area():
    def __init__(self, x=0, y=0, width=10, height=10, color=None):
        self.rect = pygame.Rect(x, y, width, height)
        self.fill_color = background
        if color:
            self.fill_color = color
    def color(self, new_color):
        self.fill_color = new_color
    def fill(self):
        pygame.draw.rect(window, self.fill_color, self.rect)
    def outline(self, frame_color, thickness):
        pygame.draw.rect(window, frame_color, self.rect, thickness)     
   
class Picture(Area):
    def __init__(self, filename, x=0, y=0, width=10, height=10):
        super().__init__(x=x, y=y, width=width, height=height, color=None)
        self.image = pygame.image.load(filename)
    def draw(self):
        window.blit(self.image, (self.rect.x , self.rect.y))

class Label(Area):
  def set_text(self, text, fsize=12, text_color=(0, 0, 0)):
        self.image = pygame.font.SysFont('Arial', fsize).render(text, True, text_color)
  def draw(self, shift_x=0, shift_y=0):
        self.fill()
        window.blit(self.image, (self.rect.x + shift_x, self.rect.y + shift_y))

platform = Picture('platform.png', 200, 330, 100, 30)
ball = Picture('ball.png', 160, 200, 50, 50)

monsters = []
n = 9

# Loop through each line
for line in range(3):
    y = 5 + (line*55) # Initial offset + offset for each line
    # Loop through each monster in the line
    for m in range(n):
        x = 5 + 27*(line) + (m*55) # Initial offset for each line + offset for each monster
        monster = Picture('enemy.png', x, y, 50, 45)
        monsters.append(monster)
    n -= 1


# State tracking variables
game_over = False

move_right = False
move_left = False

# Set the ball speed
speed_x = 3
speed_y = 3

while not game_over:
    window.fill(background)   # Redraw the background

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

        # Register the keypress for the left and right arrow keys
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RIGHT: 
                move_right = True 
            elif event.key == pygame.K_LEFT: 
                move_left = True
        elif event.type == pygame.KEYUP:
            if event.key == pygame.K_RIGHT:
                move_right = False
            elif event.key == pygame.K_LEFT:
                move_left = False

    # Change the position of the ball according to the speed
    ball.rect.x += speed_x
    ball.rect.y += speed_y

    # Move the platform based on arrow key pressed event
    if move_right:
        platform.rect.x += 5
    if move_left:
        platform.rect.x -= 5

    # Deflect ball upwards if collided with the platform
    if ball.rect.colliderect(platform.rect):
        speed_y *= -1

    # Deflect ball downwards if collided with the top wall
    if  ball.rect.y < 0:
        speed_y *= -1

    # Deflect ball if collided with the side walls
    if ball.rect.x > 450 or ball.rect.x < 0:
        speed_x *= -1

    # Game Over if the ball goes above y:350
    if ball.rect.y > 350:
        popup = Label(130, 200)
        popup.set_text("YOU LOSE", 72, (255,0,0))
        popup.draw()
        game_over = True

    platform.draw()
    ball.draw()

    # Victory if destroyed all monsters
    if len(monsters) == 0:
        popup = Label(130, 200)
        popup.set_text("YOU WIN!", 72, (0,255,0))
        popup.draw()
        game_over = True

    # Draw monsters and detect if it is touching the ball
    for monster in monsters:
        monster.draw()
        if ball.rect.colliderect(monster.rect):
            monsters.remove(monster)
            monster.fill()
            speed_y *= -1

    pygame.display.update()
    clock.tick(40)