'''
Two spinning monkey heads (modified Kivy example)
'''

from kivy.app import App
from kivy.clock import Clock
from kivy.core.window import Window
from kivy.uix.widget import Widget
from kivy.resources import resource_find
from kivy.graphics.transformation import Matrix
from kivy.graphics.opengl import glEnable, glDisable, GL_DEPTH_TEST
from kivy.graphics import (
    RenderContext, Callback, PushMatrix, PopMatrix,
    Color, Translate, Rotate, Mesh, UpdateNormalMatrix
)
from objloader import ObjFile
from overlay_shader import ShaderOverlay

from kivy.graphics import BindTexture
from kivy.core.image import Image


class Renderer(Widget):
    def __init__(self, **kwargs):

        # --- MODIFIED: Use RenderContext for shader, same as original ---
        self.canvas = RenderContext(compute_normal_mat=True)
        self.canvas.shader.source = resource_find('simple.glsl')

        # load monkey.obj
        self.scene = ObjFile(resource_find("monkey.obj"))

        super(Renderer, self).__init__(**kwargs)

        with self.canvas:
            Callback(self.setup_gl_context)

            PushMatrix()
            self.setup_scene()   # builds 2 heads now
            PopMatrix()

            Callback(self.reset_gl_context)

        Clock.schedule_interval(self.update_glsl, 1 / 60.)

    def setup_gl_context(self, *args):
        glEnable(GL_DEPTH_TEST)

    def reset_gl_context(self, *args):
        glDisable(GL_DEPTH_TEST)

    def update_glsl(self, delta):

        # projection
        asp = self.width / float(self.height)
        proj = Matrix().view_clip(-asp, asp, -1, 1, 1, 100, 1)
        self.canvas['projection_mat'] = proj

        # light
        self.canvas['diffuse_light'] = (1.0, 1.0, 0.8)
        self.canvas['ambient_light'] = (0.1, 0.1, 0.1)

        # --- MODIFIED: update BOTH head rotations ---
        self.rot1.angle += delta * 100     # left head
        self.rot2.angle -= delta * 100     # right head (opposite spin)

    def setup_scene(self):
        Color(1, 1, 1, 1)

        # original monkey data
        m = list(self.scene.objects.values())[0]

        path = resource_find("textura1.png")
        print("PNG path:", path)

        self.tex = Image(path).texture if path else None
        print("Texture object:", self.tex)
        if self.tex:
            print("Texture size:", self.tex.size)
        #self.texture = Image("textura1.png").texture
        #self.texture.wrap = 'repeat'
        #self.texture.mag_filter = 'linear'
        #self.texture.min_filter = 'linear'

      # =====================================
      # --- ADDED: FIRST HEAD (LEFT SIDE) ---
      # =====================================
        PushMatrix()               # isolate transforms
        Translate(-1.2, 0, -3)     # move first head to the left
        self.rot1 = Rotate(1, 0, 1, 0)  # store rotation ref for update_glsl()
        UpdateNormalMatrix()

        #BindTexture(texture=self.texture, index=0)
        BindTexture(texture=self.tex, index=0)
        self.canvas['texture0'] = 0

        #print("vertex_format:", m.vertex_format)
        #print("first 20 verts:", m.vertices[:20])
         
        self.mesh1 = Mesh(         # build first head mesh
            vertices=m.vertices,
            indices=m.indices,
            fmt=m.vertex_format,
            mode='triangles',
        )
        PopMatrix()

     # ======================================
     # --- ADDED: SECOND HEAD (RIGHT SIDE) ---
     # ======================================
        PushMatrix()
        Translate(1.2, 0, -3)      # move second head to the right
        self.rot2 = Rotate(1, 0, 1, 0)
        UpdateNormalMatrix()

        #BindTexture(texture=self.texture, index=0)
        BindTexture(texture=self.tex, index=0)
        self.canvas['texture0'] = 0

        self.mesh2 = Mesh(         # second mesh instance
            vertices=m.vertices,
            indices=m.indices,
            fmt=m.vertex_format,
            mode='triangles',
        )
        PopMatrix()


class RendererApp(App):
    def build(self):
        root = Renderer()           # your 3D scene
        overlay = ShaderOverlay()   # full-screen shader
        root.add_widget(overlay)    # draws on top
        return root


if __name__ == "__main__":
    RendererApp().run()
