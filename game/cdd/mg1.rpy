init python:
    import math

    class MinigameMintlien(renpy.Displayable):
        def __init__(self, **kwargs):
            super(MinigameMintlien, self).__init__(**kwargs)
            self.width = 1600
            self.height = 900

            self.bg = Solid("#FFF", xysize=(self.width, self.height)) 

        def render(self, width, height, st, at):

            r = renpy.Render(self.width, self.height)

            r_bg = renpy.render(self.bg, width, height, st, at)
            r.blit(r_bg, (200, 100))
            return r
        
screen debug:
    modal True
    add MinigameMintlien()


label before_main_menu:
    call screen debug
    return