from pygame import *
#pygame.init()
disp = display.set_mode((700, 500)) 
display.set_caption("Лабиринт")

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, x, y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
    def reset(self):
        disp.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__(player_image, player_x, player_y, player_speed)

    def update(self):
        keys_pressed = key.get_pressed()
        if keys_pressed[K_DOWN] and self.rect.y < 500 - 80:
            self.rect.y += self.speed
        if keys_pressed[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed
        if keys_pressed[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
        if keys_pressed[K_RIGHT] and self.rect.x < 700 - 80:
            self.rect.x += self.speed
        self.reset()

class Enenmy(GameSprite):
    def __init__(self,  enemy_image, enemy_x, enemy_y, enenmy_speed):
        super().__init__(enemy_image, enemy_x, enemy_y, enenmy_speed)
        self.enemy_image = transform.scale(image.load(enemy_image), (65, 65))
        self.direction = 'left'
        self.enenmy_speed = 2
        self.rect.x = enemy_x
        self.rect.y = enemy_y

    def update(self):
        if self.rect.x <= 470:
            self.direction = 'right'
        if self.rect.x > 700 - 85:
            self.direction = 'left'
        if self.direction == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed
        self.reset()

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height, image):
        super().__init__()
        self.color_1 = 255
        self.color_2 = 255
        self.color_3 = 0
        self.width = wall_width
        self.height = wall_height
        self.image = Surface((self.width, self.height))
        self.image.fill(color_1, color_2, color_3)
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y
    def draw_wall(self):
        disp.blit(self.image, (self.rect.x, self.rect.y))

background = transform.scale(image.load("background.jpg"), (700, 580))

mixer.init()

mixer.music.load("jungles.ogg")
mixer.music.play()

kick_sound = mixer.Sound("kick.ogg")
win_sound = mixer.Sound("money.ogg")

hero_sprite = Player('hero.png', 65, 65, 10)
cyborg_sprite = Enenmy('cyborg.png', 400, 300, 2)
klad_sprite = transform.scale(image.load("treasure.png"), (50, 50))

clock = time.Clock()
FPS = 60

game = True
finish = False  

while game:
    for e in event.get():
        if e.type == QUIT: 
            game = False


    disp.blit(background, (0, 0))
    disp.blit(klad_sprite, (600, 400))

    if finish != True:
        hero_sprite.update()
        cyborg_sprite.update()
    clock.tick(FPS)
    display.update()