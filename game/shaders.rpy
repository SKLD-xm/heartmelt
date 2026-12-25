# all docs 4 model rendering: https://www.renpy.org/doc/html/model.html
define config.log_gl_shaders = True

init python: 
    from renpy.uguu import GL_REPEAT
    import math
    renpy.register_shader('hm.tile',
        variables='''
        uniform sampler2D tex0;
        uniform float u_time;
        in vec2 a_tex_coord;
        out vec2 v_tex_coord;
        ''',
        vertex_201='''
        v_tex_coord=a_tex_coord;
        ''',
        fragment_201='''
        vec2 uv = vec2(8.0,4.5)*v_tex_coord + 0.25*(u_time);
        fragment_color = texture(tex0, uv);
        '''
    )

    def lissajous(trans, st, at):
        trans.xoffset = 15*math.sin(st)
        trans.yoffset = 15*math.sin(st)*math.cos(st)
        return 0
    
    def flicker(trans, st, at):
        trans.alpha = 1 if trans.alpha == 0.0 else 0.0
        if at > 7 and trans.alpha == 1:
            return None 
        return 0.03*math.exp(st)
    
transform tile:
    subpixel True
    mesh True
    gl_texture_scaling 'nearest' 
    gl_texture_wrap (GL_REPEAT, GL_REPEAT)
    block:
        parallel:
            pause 0.55
            ypan 0
            ease_cubic 1.75 ypan 360
            ypan 0 # for some reason this being >0 lags like crazy
        parallel:
            shader 'hm.tile'
            matrixcolor HueMatrix(0) 
            ease 3.55 matrixcolor HueMatrix(64) 
            ease 1.25 matrixcolor HueMatrix(0) 
            pause 0
            repeat

transform hover:
    subpixel True
    xpos 1175
    function lissajous

transform scroll:
    subpixel True
    gl_texture_wrap (GL_REPEAT, GL_REPEAT)
    xpan 0
    linear 128 xpan 360.0
    repeat

transform appear(z, x, z2):
    subpixel True
    yoffset 1200 * z
    xoffset (614 - x) * z * 0.2
    zoom z2 * 0.89
    time 1.0
    parallel:
        easein_cubic 1.75 yoffset 0
    parallel:
        pause 0.1
        ease 1.5 zoom z2 xoffset 0
    
transform slide(t):
    subpixel True
    xoffset 1000
    time t
    easein_cubic 2 xoffset 0

transform blink(t, n):
    function flicker

transform vslide(t, s=1):
    subpixel True
    yoffset 250*s
    time t
    easein_quint 1 yoffset 0

image kyoki:
    "images/kyoki_splash.png"
    xcenter 784 ycenter 588 zoom 0.90
    appear(0.90, 784, 1.00)
image voidlien:
    "images/voidlien_splash.png"
    xcenter 350 ycenter 600 zoom 0.93
    appear(0.93, 350, 1.00)
image citrust:
    "images/citrust_splash.png"
    xcenter 472 ycenter 790 zoom 0.97
    appear(0.97, 472, 1.00)
image mintlien:
    "images/mintlien_splash.png"
    xcenter 850 ycenter 784 zoom 1.00
    appear(1.00, 850, 1.00)