from pygame  import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()

        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys = key.get_pressed()

        if keys[K_LEFT] and self.rect.x > 5:
            self.rect.x -= self.speed
            
        if keys[K_RIGHT] and self.rect.x < win_width - 60 :
            self.rect.x += self.speed

        if keys[K_UP] and self.rect.y > 5:
            self.rect.y -= self.speed

        if keys[K_DOWN] and self.rect.y < win_width - 60 :
            self.rect.y -= self.speed

class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__(player_image, player_x, player_y, player_speed)

        self.side = "left"

    def update(self):

        if self.rect.x <= 220 :
            self.side = "right"

        if self.rect.x >= 500 :
            self.side = "left"

        if self.side == "left":
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, wall_x, wall_y, wall_width, wall_height):
        super().__init__()


        self.image = Surface((wall_width, wall_height))
        self.image.fill((color_1, color_2, color_3))

        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))





#Game scene:
win_width = 700 
win_height = 500
window = display.set_mode((win_width, win_height))
display. set_caption("Maze")
background = transform.scale(image.load("background.jpg"), (win_width, win_height))



player = Player("hero.png", 20, 450, 4)
monster = Enemy("cyborg.png", 350, 250, 2)
final = GameSprite("treasure.png", 600, 450, 0)

w1 = Wall(154,205,50,100,20,450,10)
w2 = Wall(154,205,50,100,480,350,10)
w3 = Wall(154,205,50,100,20,10,380)

w4 = Wall(154,205,50,200,130,350,10)
w5 = Wall(154,205,50,200,130,10,350)
w6 = Wall(154,205,50,100,20,10,380)
w7 = Wall(154,205,50,200,480,400,10)
w8 = Wall(154,205,50,200,130,10,350)
walls = [w1, w2, w3, w4, w5, w6, w7, w8]

font.init()

font1 = font.SysFont('Arial', 70)
win_text = font1.render("YOU WIN!", True, (255, 215, 0))
lose_text = font1.render("YOU LOSE!", True, (255, 0, 0))



#Game characters:
# packman = GameSprite('hero.png', 5, win_height - 80, 4)
# monster = GameSprite('cyborg.png', win_width - 80, 280, 2)
# final = GameSprite('treasure.png', win_width - 120, win_height - 80, 0)
# Tiki = GameSprite('yaping.JPEG', win_width - 350, 100, -2)

finish = False
game = True
clock = time. Clock()
FPS = 60

#music
mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play(-1)

money = mixer.Sound('money.ogg')
kick = mixer.Sound('kick.ogg')

while game:
    for e in event.get():
        if e.type == QUIT:
            game = False

        if not finish:
            

            window.blit(background, (0, 0))
            player.update()
            player.reset()
            monster.update()
            # packman.reset()
            monster.reset()
            final.reset()
            # Tiki.reset()

            for wall in walls :
                wall.draw_wall()

            lose_game = sprite.collide_rect(player, monster)

            for wall in walls :
                if sprite.collide_rect(player, wall) :
                    lose_game = True

            if lose_game :

                finish = True

                window.blit(lose_text, (180, 220))

                kick.play()

        if sprite.collide_rect(player, final):

            finish = True

            window.blit(win_text,(180, 220))

            money.play()




    display.update()
    clock.tick(FPS)
