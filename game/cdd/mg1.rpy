init python:
    import math

    ### Hardcode the .get_size() stuff later!

    class MinigameMintlien(renpy.Displayable):
        ### custom private callbacks 4 transform!! god I love easing
        @staticmethod 
        def _mv(t, /):
            return _warper.easeout_cubic(min(1.0, t/2.0))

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

            self.st_1 = None
            self.clock = [[0, 2]]
        def render(self, width, height, st, at):

            if self.st_1 is None:
                self.st_1 = st
            
            self.clock[0][0] += st - self.st_1
            self.st_1 = st

            if self.clock[0][0] >= self.clock[0][1]:
                self.girl_pos_ease[0] = self.girl_pos
                self.girl_pos_ease[1] = renpy.random.randint(0, self.width)    
                self.clock[0][0] -= self.clock[0][1]
            
            self.girl_pos = self.girl_pos_ease[0] + (self.girl_pos_ease[1] - self.girl_pos_ease[0]) * self._mv(self.clock[0][0])

            r = renpy.Render(self.width, self.height)
            
            r_bg = renpy.render(self.bg, width, height, st, at)
            r_girl = renpy.render(self.girl, width, height, st, at)
            r_bsk = renpy.render(self.bsk, width, height, st, at)

            r.blit(r_bg, (0, 0))
            r.blit(r_girl, (self.girl_pos, 100))
            r.blit(r_bsk, (self.bsk_pos, self.height - r_bsk.get_size()[1])) 

            renpy.redraw(self, 0)
            return r

        def event(self, ev, x, y, st):
            if 0 < x and x < self.width:
                self.bsk_pos = max(0, min(x - 150, self.width - 300))
        
screen debug:
    modal True
    add MinigameMintlien():
        xalign 0.5
        yalign 0.5


label before_main_menu:
    call screen debug
    return