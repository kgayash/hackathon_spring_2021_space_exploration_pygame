## Krrish Gayash
## 7 years old
## Theme of project - "Space Exploration"
## Name of project - "Mars Rover Launch"
import pygame
import math
from pygame.locals import*
from pygame.time import*

W=850
screen=pygame.display.set_mode((W,W))
pygame.display.set_caption("MARS ROVER LAUNCH")
## Moving model of the inner solar system
print("try to press the 'L' key when earth & mars are closest together for launch success")
sun=(249,215,28)
mercury=(219,206,202)
venus=(139,125,130)
earth=(59,93,56)
mars=(147,72,56)
orbit=(255,255,255)
sr=50
mr=10
vr=20
er=40
msr=30
xm=0
ym=0
xv=0
yv=0
xe=0
ye=0
xms=0
yms=0
t=0
distance=0
success=0;
#xm=100*math.cos(t)
#ym=100*math.sin(t)
while True:
    for i in  range(0,360):
        pygame.time.wait(8)
        xm=100*math.cos(math.radians(i*4))
        ym=100*math.sin(math.radians(i*4))
        xv=200*math.cos(math.radians(i*3))
        yv=200*math.sin(math.radians(i*3))
        xe=300*math.cos(math.radians(i*2))
        ye=300*math.sin(math.radians(i*2))
        xms=400*math.cos(math.radians(i))
        yms=400*math.sin(math.radians(i))
        
        screen.fill((0,0,0))
        
        if(success==0):
            pygame.draw.rect(screen,(255,255,255),(800,50,30,30))
            
        if(success==1):
            pygame.draw.rect(screen,(0,255,0),(800,50,30,30))
            
        if(success==-1):
            pygame.draw.rect(screen,(255,0,0),(800,50,30,30))
            
        pygame.draw.circle(screen,(sun),(W/2,W/2),sr)
        pygame.draw.circle(screen,(orbit),(W/2,W/2),100,2)
        pygame.draw.circle(screen,(orbit),(W/2,W/2),200,2)
        pygame.draw.circle(screen,(orbit),(W/2,W/2),300,2)
        pygame.draw.circle(screen,(orbit),(W/2,W/2),400,2)
        pygame.draw.circle(screen,(mercury),(xm+W/2,ym+W/2),mr)
        pygame.draw.circle(screen,(venus),(xv+W/2,yv+W/2),vr)
        pygame.draw.circle(screen,(earth),(xe+W/2,ye+W/2),er)
        pygame.draw.circle(screen,(mars),(xms+W/2,yms+W/2),msr)
        pygame.display.update()

        for event in pygame.event.get():
                    if event.type==QUIT:
                       pygame.quit()
                       exit
                    if event.type==KEYDOWN:
                       if event.key==pygame.K_l:
                           distance=math.dist([xe,ye],[xms,yms])
                           if distance<150:
                               print("launch success!")
                               success=1
                           else:
                               print("launch failed!")
                               success=-1
                   
                       
