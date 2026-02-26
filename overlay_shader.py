# overlay_shader.py
from kivy.uix.widget import Widget
from kivy.graphics import RenderContext, Mesh
from kivy.resources import resource_find
from kivy.core.window import Window


class ShaderOverlay(Widget):
    def __init__(self, **kwargs):
        # Use our own RenderContext so we can attach the overlay shader
        self.canvas = RenderContext()
        self.canvas.shader.source = resource_find('overlay_shader.glsl')

        super().__init__(**kwargs)

        # Screen size in pixels
        w, h = Window.width, Window.height

        # Center of the screen in pixels
        #cx = w // 2
        cx=w//2
        cy = h // 2

        # 7 consecutive pixels horizontally:
        # cx-3, cx-2, cx-1, cx, cx+1, cx+2, cx+3
        xs = [cx - 3, cx - 2, cx - 1, cx, cx + 1, cx + 2, cx + 3]

        # Two rows: one at cy, one underneath at cy - 1
        y_top = cy
        y_bottom = cy - 1

        # Build vertex list: (x0,y_top), (x1,y_top), ... (x6,y_top),
        #                    (x0,y_bottom) ... (x6,y_bottom)
        vertices = []
        for y in (y_top, y_bottom):
            for x in xs:
                vertices.extend([float(x), float(y)])

        # 14 points total
        indices = list(range(14))

        with self.canvas:
            Mesh(
                vertices=vertices,
                indices=indices,
                fmt=[(b'a_pos', 2, 'float')],  # must match "attribute vec2 a_pos"
                mode='points',                  # draw POINTS (1 pixel each)
            )

        # Set u_resolution uniform so the shader can convert pixels -> clip space
        self.canvas['u_resolution'] = (float(w), float(h))
