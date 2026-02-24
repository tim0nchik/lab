#создай игру "Лабиринт"!
from pygame import *


WINDOW_WIDTH = 700
WINDOW_HEIGHT = 500
finish = False

window = display.set_mode((WINDOW_WIDTH,WINDOW_HEIGHT))
display.set_caption('maze')

timer = time.Clock()

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.set_volume(0.05)
mixer.music.play(-1)

win_sound = mixer.Sound('money.ogg')
lose_sound = mixer.Sound('kick.ogg')

font.init()
font1 = font.Font(None, 70)

win_lb = font1.render('You win', True, (0, 200, 0))
lose_lb = font1.render('You lose', True, (0, 0, 200))

bg = transform.scale(image.load('background.jpg'), (WINDOW_WIDTH, WINDOW_HEIGHT))

class Gamesprite(sprite.Sprite):
    def __init__(self, image_, x, y, speed):
        super().__init__()
        self.image = transform.scale(image.load(image_), (65, 65))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(Gamesprite):
    def update(self):
        keys = key.get_pressed()
        if keys[K_w] and self.rect.y >= 0:
            self.rect.y  -= 5
        if keys[K_s] and self.rect.y <= WINDOW_HEIGHT-self.rect.height:
            self.rect.y += 5
        if keys[K_a] and self.rect.x >= 0:
            self.rect.x -= 5
        if keys[K_d] and self.rect.x <= WINDOW_WIDTH-self.rect.width:
            self.rect.x += 5


class Cyborg(Gamesprite):
    def __init__(self,image_, x, y, speed,vec):
        self.vec =  vec
        super().__init__(image_, x, y, speed)
    def update(self):
        if self.vec == 'right':
            self.rect.x +=self.speed
            if self.rect.x >= 650:
                self.vec = 'left'
        if self.vec == 'left':
            self.rect.x -=self.speed
            if self.rect.x <= 450:
                self.vec = 'right'

class Wall(sprite.Sprite):
    def __init__(self,color,x,y,width,height):
        super().__init__()
        self.image = Surface((width,height))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
        



player = Player('hero.png', 50, 400, 5)
cyborg = Cyborg('cyborg.png', 600, 250, 3,'right')
treasure = Gamesprite('treasure.png', 550, 400, 0)
wall1 = Wall((200,0,0), 150, 150, 5, 350)
wall2 = Wall((200,0,0), 300, 0, 5, 350)
wall3 = Wall((200,0,0), 450, 150, 5 , 350)
wall4 = Wall((200,0,0), 530, 150, 170, 5 )


game = True

while game:
    
    for e in event.get():
        if e.type == QUIT:
            game = False
        if e.type == KEYDOWN:
            if e.key == K_r:
                player.rect.x = 50
                player.rect.y = 400
                finish = False
    if not finish:
        window.blit(bg, (0, 0))
        player.update()
        cyborg.update()
        player.reset()
        cyborg.reset()
        treasure.reset()
        wall1.reset()
        wall2.reset()
        wall3.reset()
        wall4.reset()
        if (sprite.collide_rect(player, wall1)
            or sprite.collide_rect(player, wall2)
            or sprite.collide_rect(player, wall3)
            or sprite.collide_rect(player, wall4)
            or sprite.collide_rect(player, cyborg)):
            finish = True
            lose_sound.play()
            window.blit(lose_lb, (200, 200))
        if sprite.collide_rect(player, treasure):
            finish = True
            win_sound.play()
            window.blit(win_lb, (200, 200))
    

    display.update()
    timer.tick(60)