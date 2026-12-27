init python:
    import math
    import pygame

    def lerp(a, b, f, t) -> float:
        return a + (b - a) * f(t)

    class MinigameMintlien(renpy.Displayable):
        ### custom private callback for lerp
        @staticmethod 
        def _mv(t, /):
            return _warper.easein_quint(min(1.0, t/2.0))

        @staticmethod
        def _up(a, k, t) -> float:
            return a*(t-math.sqrt(k/a))**2 - 100

        def __init__(self, **kwargs):
            
            super(MinigameMintlien, self).__init__(**kwargs)
            self.width = 1600
            self.height = 900

            self.bsk_pos = 0

            self.girl_pos = 0
            self.girl_pos_ease = [0, 0]

            self.bg = Solid("#FFF", xysize=(self.width, self.height)) 
            self.girl = Solid("#00F", xysize=(75, 75))
            self.bsk = Solid("#F00", xysize=(300,150))
            self.obj = Solid("#0F0", xysize=(100,100))
            self.bsk_rect = pygame.Rect((0, self.height - 150), (300, 150))

            self.st_1 = None
            self.clock = {
                "move": [0, 2], 
                "object": [0, 1]
            }

            self.instances = []
            self.clean = []

        def render(self, width, height, st, at):

            self.instances = self.clean
            self.clean = []

            if self.st_1 is None:
                self.st_1 = st
            
            delta = st - self.st_1
            self.clock["move"][0] += delta
            self.clock["object"][0] += delta
            for _ in self.instances:
                _[1] += delta 
            self.st_1 = st
            
            if self.clock["move"][0] >= self.clock["move"][1]:
                self.girl_pos_ease[0] = self.girl_pos
                self.girl_pos_ease[1] = renpy.random.randint(150, 1450)    
                self.clock["move"][0] -= self.clock["move"][1]
            
            self.girl_pos = lerp(self.girl_pos_ease[0], self.girl_pos_ease[1], self._mv, self.clock["move"][0])

            r = renpy.Render(self.width, self.height)
            
            r_bg = renpy.render(self.bg, width, height, st  , at)
            r_girl = renpy.render(self.girl, width, height, st, at)
            r_bsk = renpy.render(self.bsk, width, height, st, at)

            r.blit(r_bg, (0, 0))
            r.blit(r_girl, (self.girl_pos, 100))
            r.blit(r_bsk, (self.bsk_pos, self.height - 150)) 

            if self.clock["object"][0] >= self.clock["object"][1]:
                self.instances.append([pygame.Rect((self.girl_pos, 0), (100, 100)), 0])
                self.clock["object"][0] -= self.clock["object"][1]

            for _ in self.instances:
                _[0].y = self._up(700, 170, _[1])
                if _[0].y >= self.height:
                    continue
                if _[0].colliderect(self.bsk_rect):
                    print("got it")
                    # do smth idk 
                else:
                    r_obj = renpy.render(self.obj, width, height, st, at)
                    r.blit(r_obj, (_[0].x, _[0].y))  
                    self.clean.append(_)

            renpy.redraw(self, 0)
            return r

        def event(self, ev, x, y, st):
            if 0 < x and x < self.width:
                self.bsk_pos = max(0, min(x - 150, self.width - 300))
                self.bsk_rect.x = self.bsk_pos
screen debug:
    modal True
    add MinigameMintlien(): 
        xalign 0.5
        yalign 0.5


label before_main_menu:
    call screen debug
    return