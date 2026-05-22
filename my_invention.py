import pygame
pygame.init()
WIDTH=900
HEIGHT=700
font_size = 32
my_font = pygame.font.SysFont(None, font_size)
RADIUS=20
display=pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("pong game😀😆😎😉")
running=True
sx=10
sy=10
x=100
y=200
RED=(255,0,0)
GREEN=(0,255,0)
YELLOW=(255,255,255)
OLO=(0,255,255)
BLUE=(0,0,255)
WHITE=(255,255,255)
GREY=(128,128,128)
BLACK=(0,0,0)
display.fill(BLACK)
clock=pygame.time.Clock()
rec=10
rec2=10
c=0
d=0
b=0
a=0
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    if pygame.event==pygame.KEYDOWN:
        if event.key==pygame.K_UP:
            rec=rec-x
        if event.key==pygame.K_DOWN:
            rec=rec+y

    clock.tick(60)
    x+=sx
    y+=sy
    if x<RADIUS:
        b=b+1
        sx=-sx
    if y<RADIUS:
        a=a+1
        sy=-sy
    if x+RADIUS>WIDTH:
        c=c+1
        sx=-sx
    if y+RADIUS>HEIGHT:
        d=d+1
        sy=-sy
    display.fill(BLACK)
    pygame.draw.circle(display,WHITE,(x,y),RADIUS)
    display.blit(my_font.render(f"the ball touched left side {b} time",False, YELLOW), (10,0))
    display.blit(my_font.render(f"the ball touched up {a} time",False, YELLOW), (600,0))
    display.blit(my_font.render(f"the ball touched right side {c} time",False, YELLOW), (525,100))
    display.blit(my_font.render(f"the ball touched down {d} time",False, YELLOW), (10,100))
    pygame.display.update()
pygame.quit()
