default mg_1on = False

init python:
    import math
    import pygame

    def lerp(a, b, f, t) -> float:
        return a + (b - a) * f(t)

    class MinigameMintlien(renpy.Displayable):
        ### custom private callback for lerp
        @staticmethod
        def _mv(t, /):
            return _warper.easein_quint(min(1.0, t / 2.0))

        @staticmethod
        def _up(a, k, t) -> float:
            return a * (t - math.sqrt(k / a)) ** 2

        @staticmethod
        def _bimodal(pseudo_l, pseudo_h, l, h):
            while True:
                n = (
                    renpy.random.choice([-1.0, 1.0]) * 700.0
                    + renpy.random.gauss(0.0, 45.0)
                    + (pseudo_l + pseudo_h) / 2
                )
                if l < n < h:
                    return n

        def __init__(self, **kwargs):
            super(MinigameMintlien, self).__init__(**kwargs)
            self.width = 1600
            self.height = 900

            self.bsk_pos = 0
            self.score = 0
            self._last_score = -1
            self._last_time_str = ""

            self.girl_pos = 0
            self.girl_pos_ease = [0, 0]

            self.bg = Solid("#FFF", xysize=(self.width, self.height))
            self.girl = Solid("#00F", xysize=(75, 75))
            self.bsk = Solid("#F00", xysize=(300, 150))
            self.obj = Solid("#0F0", xysize=(100, 100))
            self.score_display = Text("Score: 0", color="#000")
            self.time_display = Text("", color="#000")
            self.bsk_rect = pygame.Rect((0, self.height - 150), (300, 150))

            self.st_1 = None
            self.clock = {
                "move": [0, 1],
                "object": [0, 0.7]
            }

            self.instances = []
            self.clean = []

        def visit(self):
            return [self.bg, self.girl, self.bsk, self.obj, self.score_display, self.time_display]

        def render(self, width, height, st, at):
            if st >= 60 or (not store.mg_1on):
                self.instances = []
                self.clean = []
                renpy.hide_screen("boutique_bonanza")
                return renpy.Render(0, 0)

            self.instances = self.clean
            self.clean = []

            if self.st_1 is None:
                self.st_1 = st

            delta = st - self.st_1
            self.clock["move"][0] += delta
            self.clock["object"][0] += delta
            for inst in self.instances:
                inst[1] += delta
            self.st_1 = st

            if self.clock["move"][0] >= self.clock["move"][1]:
                self.girl_pos_ease[0] = self.girl_pos
                self.girl_pos_ease[1] = self._bimodal(150, 1375, 0, self.width - 75)
                self.clock["move"][0] = 0
                self.clock["move"][1] = renpy.random.uniform(0, 0.7)

            self.girl_pos = lerp(self.girl_pos_ease[0], self.girl_pos_ease[1], self._mv, self.clock["move"][0])

            if self.score != self._last_score:
                self._last_score = self.score
                self.score_display.set_text(f"Score: {self.score}")

            time_str = f'{{size=+15}}{int(st)}{{/size}}{f"{st % 1:.2f}"[1:]} / {{size=-15}}60.00{{/size}}'
            if time_str != self._last_time_str:
                self._last_time_str = time_str
                self.time_display.set_text(time_str)

            r = renpy.Render(self.width, self.height)

            r_bg = renpy.render(self.bg, width, height, st, at)
            r_girl = renpy.render(self.girl, width, height, st, at)
            r_bsk = renpy.render(self.bsk, width, height, st, at)
            r_dis = renpy.render(self.score_display, width, height, st, at)
            r_time = renpy.render(self.time_display, width, height, st, at)

            r.blit(r_bg, (0, 0))
            r.blit(r_girl, (self.girl_pos, 100))
            r.blit(r_bsk, (self.bsk_pos, self.height - 150))
            r.blit(r_dis, (100, 100))
            r.blit(r_time, (100, 200))

            if self.clock["object"][0] >= self.clock["object"][1]:
                self.instances.append([pygame.Rect((self.girl_pos, 100), (100, 100)), 0])
                self.clock["object"][0] = 0
                self.clock["object"][1] = renpy.random.uniform(0.2, 0.8)

            r_obj = renpy.render(self.obj, width, height, st, at) if self.instances else None
            for inst in self.instances:
                inst[0].y = self._up(4096, 100, inst[1])
                if inst[0].y >= self.height:
                    continue
                if inst[0].colliderect(self.bsk_rect):
                    self.score += 1
                else:
                    r.blit(r_obj, (inst[0].x, inst[0].y))
                    self.clean.append(inst)

            renpy.redraw(self, 0)
            return r

        def event(self, ev, x, y, st):
            if 0 <= x <= self.width:
                self.bsk_pos = max(0, min(x - 150, self.width - 300))
                self.bsk_rect.x = self.bsk_pos

screen boutique_bonanza:
    modal True
    on "show" action SetVariable("mg_1on", True)
    on "hide" action SetVariable("mg_1on", False)
    add MinigameMintlien():
        xalign 0.5
        yalign 0.5
    vbox:
        align (0.85, 0.85)
        textbutton "Back" action [SetVariable("mg_1on", False), Hide("boutique_bonanza")]
