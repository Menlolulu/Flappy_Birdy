# hw add yellow circle for bird
# 2 green rectangles for pipes
# 2 white circles for clouds
# Example file showing a basic pygame "game loop"
import pygame
import random

pygame.init()

##############################
# CONFIGURATION
##############################
SCREEN_WIDTH = 600
SCREEN_HEIGHT = 600

PIPE_WIDTH = 52
PIPE_NUMBER = 3
PIPE_STARTING_X = -PIPE_WIDTH
PIPE_X_SPACING = (SCREEN_WIDTH + PIPE_WIDTH - (PIPE_NUMBER * PIPE_WIDTH)) / PIPE_NUMBER + PIPE_WIDTH
PIPE_Y_SPACING = 175
BIRD_RADIUS = 16

GAME_OVER_FONT = pygame.font.SysFont("Comfortaa", 60)
GAME_OVER_TEXT = GAME_OVER_FONT.render("GAME OVER", False, "red")
SCORE_FONT = pygame.font.SysFont("Phosphate",30)

BIRDY_IMAGE = pygame.image.load("yellowbird-downflap.png")
GAME_OVER_IMAGE = pygame.image.load("gameover.png")
BASE_IMAGE = pygame.image.load("base.png")
GREEN_PIPE_IMAGE = pygame.image.load("pipe-green.png")
GREEN_PIPE_IMAGE_FLIPED = pygame.image.load("pipe-green-fliped.png")
##############################
# CLASSES
##############################
class Bird:
    def __init__(self):
        self.x = 100
        self.y = 100
        self.velocity = 0
        self.life = True
    
    def draw(self):
        screen.blit(BIRDY_IMAGE, (self.x - BIRD_RADIUS, self.y - BIRD_RADIUS))
        # pygame.draw.circle(screen, "yellow", (self.x, self.y), BIRD_RADIUS)
    
    def gravity(self):
        self.y += self.velocity
        self.velocity += 0.15
        if self.y >= SCREEN_HEIGHT - BIRD_RADIUS - 50:
            self.y = SCREEN_HEIGHT - BIRD_RADIUS - 50
            self.life = False
        if self.y <= BIRD_RADIUS:
            self.y = BIRD_RADIUS
            self.life = False

    def jump(self):
        if self.life == True:
            self.velocity = -4

class Pipe:
    def __init__(self, x):
        self.x = x
        self.y = random.randint(45, 320)
    
    def draw(self):
        screen.blit(GREEN_PIPE_IMAGE_FLIPED,(self.x,self.y-320))
        screen.blit(GREEN_PIPE_IMAGE,(self.x,self.y+PIPE_Y_SPACING))
        # pygame.draw.rect(screen, "#34601e", (
        #     self.x,
        #     0,
        #     52,
        #     self.y
        # ))
        # pygame.draw.rect(screen, "#34601e", (
        #     self.x, 
        #     self.y + PIPE_Y_SPACING,
        #     52,
        #     SCREEN_HEIGHT - self.y - PIPE_Y_SPACING
        # ))
    
    def move(self):
        global score
        self.x -= 1 + 0.1 * score
        if self.x < -52:
            self.x = 600
            self.y = random.randint(45, 320)
            score += 1
    
    def kill_bird(self, bird):
        if (
            bird.x - BIRD_RADIUS >= self.x - BIRD_RADIUS * 2 and
            bird.x - BIRD_RADIUS <= self.x + 52 and
            bird.y - BIRD_RADIUS >= self.y + PIPE_Y_SPACING - BIRD_RADIUS * 2 and
            bird.y - BIRD_RADIUS <= self.y + PIPE_Y_SPACING + SCREEN_HEIGHT - self.y - PIPE_Y_SPACING
        ):
            bird.life = False
        if (
            bird.x - BIRD_RADIUS >= self.x - BIRD_RADIUS * 2 and
            bird.x - BIRD_RADIUS <= self.x + 52 and
            bird.y - BIRD_RADIUS >= 0 and
            bird.y - BIRD_RADIUS <= self.y
        ):
            bird.life = False


##############################
# SETUP
##############################
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True
playing = False
score = 0

pipes = []
bird = Bird()

# # 150, 300, 450, 600
# for i in range(PIPE_NUMBER):
#     pipe = Pipe(PIPE_X_SPACING * i + PIPE_STARTING_X)
#     pipes.append(pipe)
pipes.append(Pipe(300))
pipes.append(Pipe(600))


##############################
# MAIN GAME
##############################
def draw_pipe(x, height):
    pygame.draw.rect(screen, "#34601e", (
        x,
        0,
        52,
        height
    ))
    pygame.draw.rect(screen, "#34601e", (
        x,
        height + PIPE_Y_SPACING,
        52,
        SCREEN_HEIGHT - height - PIPE_Y_SPACING
    ))

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            bird.jump()
            playing = True
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            bird.jump()
            playing = True
        if event.type == pygame.MOUSEBUTTONDOWN and bird.life == False:
            mouse_pos = pygame.mouse.get_pos() # [x, y]
            if (
                mouse_pos[0] > SCREEN_WIDTH/2 - GAME_OVER_IMAGE.get_width() / 2 and
                mouse_pos[0] < SCREEN_WIDTH/2 - GAME_OVER_IMAGE.get_width() / 2 + GAME_OVER_IMAGE.get_width() and
                mouse_pos[1] > SCREEN_HEIGHT/2 - GAME_OVER_IMAGE.get_height() / 2 and
                mouse_pos[1] < SCREEN_HEIGHT/2 - GAME_OVER_IMAGE.get_height() / 2 + GAME_OVER_FONT.get_height()
            ):
                score = 0
                playing = False
                bird = Bird()
                pipes = []
                pipes.append(Pipe(300))
                pipes.append(Pipe(600))


    # fill the screen with a color to wipe away anything from last frame
    screen.fill("cyan")

    # RENDER YOUR GAME HERE
    for i in range(len(pipes)):
        pipes[i].draw()
    
    bird.draw()

    if bird.life==False:
        screen.blit(GAME_OVER_IMAGE, (SCREEN_WIDTH/2 - GAME_OVER_IMAGE.get_width() / 2, SCREEN_HEIGHT/2 - GAME_OVER_IMAGE.get_height() / 2))
    
    SCORE_TEXT = SCORE_FONT.render(f"Score: {score}", False, "black")
    screen.blit(SCORE_TEXT, (10, 10))

    screen.blit(BASE_IMAGE,(0, SCREEN_HEIGHT - 50))

    # flip() the display to put your work on screen
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60

    if playing == True:
        # moves the pipes to the left
        for i in range(len(pipes)):
            if bird.life:
                pipes[i].move()
                pipes[i].kill_bird(bird)
        # move the bird up and down
        bird.gravity()

pygame.quit()