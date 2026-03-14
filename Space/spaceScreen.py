"""
Real 3D sphere on a black background using PyOpenGL + GLUT.

Concepts you’ll learn here:
- The render loop (display callback)
- Clearing the screen + depth buffer
- Projection vs model-view matrices
- Camera placement (gluLookAt)
- Lighting + materials (basic shading)
- Drawing a sphere mesh (glutSolidSphere)
"""

from OpenGL.GL import *       # Core OpenGL functions (glClear, glEnable, glLightfv, etc.)
from OpenGL.GLU import *      # Utility library (gluPerspective, gluLookAt)
from OpenGL.GLUT import *     # Windowing + callbacks + simple shapes (glutSolidSphere)

# Window size (pixels)
W, H = 800, 600


def init_opengl_state():
    """
    One-time OpenGL state setup.
    Think of this as configuring the renderer.
    """
    # Background color when we clear the screen: black (R,G,B,A)
    glClearColor(0.0, 0.0, 0.0, 1.0)

    # Enable depth testing so nearer triangles properly hide farther ones.
    # Without this, the sphere will look “wrong” because draw order would matter.
    glEnable(GL_DEPTH_TEST)

    # Smooth shading makes lighting interpolate nicely across polygons
    glShadeModel(GL_SMOOTH)

    # --- Lighting setup ---
    # OpenGL lighting is an old fixed-function pipeline, but great for learning basics.
    glEnable(GL_LIGHTING)   # turn on lighting calculations
    glEnable(GL_LIGHT0)     # turn on a particular light (LIGHT0)

    # Position the light.
    # 4th value is "w":
    #   w = 1.0 -> point light (located at x,y,z)
    #   w = 0.0 -> directional light (coming from direction x,y,z)
    glLightfv(GL_LIGHT0, GL_POSITION, (1.0, 1.0, 2.0, 1.0))

    # Control light color components (RGBA):
    glLightfv(GL_LIGHT0, GL_DIFFUSE,  (1.0, 1.0, 1.0, 1.0))   # main light
    glLightfv(GL_LIGHT0, GL_SPECULAR, (1.0, 1.0, 1.0, 1.0))   # shiny highlight
    glLightfv(GL_LIGHT0, GL_AMBIENT,  (0.1, 0.1, 0.1, 1.0))   # faint base light

    # --- Material setup ---
    # Materials define how objects respond to light.
    # We’ll use a white-ish material so you can see the shading.
    glMaterialfv(GL_FRONT, GL_AMBIENT,   (0.2, 0.2, 0.2, 1.0))
    glMaterialfv(GL_FRONT, GL_DIFFUSE,   (0.9, 0.9, 0.9, 1.0))
    glMaterialfv(GL_FRONT, GL_SPECULAR,  (1.0, 1.0, 1.0, 1.0))
    glMaterialf(GL_FRONT, GL_SHININESS,  64.0)  # higher = smaller, sharper highlight


def set_camera():
    """
    Set up the camera/view transform.

    In classic OpenGL, you usually:
    1) select the model-view matrix
    2) load identity
    3) apply camera transform (view)
    4) apply model transforms (object positioning/rotation)
    """
    glMatrixMode(GL_MODELVIEW)
    glLoadIdentity()

    # gluLookAt(eye, target, up):
    # eye    = where the camera is
    # target = what the camera looks at
    # up     = which direction is "up" (usually +Y)
    gluLookAt(
        0.0, 0.0, 3.0,   # camera position (x,y,z)
        0.0, 0.0, 0.0,   # look-at target (the origin)
        0.0, 1.0, 0.0    # up direction
    )


def draw_scene():
    """
    The display callback: GLUT calls this whenever it wants you to draw a frame.
    This is your main render function.
    """
    # Clear the screen (color) and also clear the depth buffer
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)

    # Set camera transform each frame (safe & common)
    set_camera()

    # --- Draw a sphere at the origin ---
    # glutSolidSphere(radius, slices, stacks)
    # - radius: size of sphere in world units
    # - slices/stacks: mesh resolution (higher = smoother, slower)
    glutSolidSphere(0.4, 48, 48)

    # Swap the back buffer to the front (double-buffering)
    glutSwapBuffers()


def on_resize(width, height):
    """
    Called by GLUT whenever the window is resized.

    Here we:
    - set the viewport to the new window size
    - set the projection matrix (perspective)
    """
    if height == 0:
        height = 1  # avoid divide by zero

    # Viewport: maps normalized device coordinates to window pixels
    glViewport(0, 0, width, height)

    # Projection matrix defines how 3D maps to 2D (perspective/orthographic)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()

    aspect = width / float(height)

    # gluPerspective(fov_y_degrees, aspect, near, far)
    # near/far define the visible depth range (clipping planes)
    gluPerspective(45.0, aspect, 0.1, 100.0)

    # Switch back to model-view for drawing
    glMatrixMode(GL_MODELVIEW)


def main():
    """
    Program entry point:
    - initialize GLUT
    - create a window
    - register callbacks
    - enter GLUT main loop
    """
    glutInit()  # initialize GLUT

    # GLUT_DOUBLE = double buffering (smooth animation)
    # GLUT_RGB    = RGB color buffer
    # GLUT_DEPTH  = depth buffer for 3D occlusion
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)

    glutInitWindowSize(W, H)
    glutCreateWindow(b"3D Sphere (PyOpenGL + GLUT)")

    init_opengl_state()

    # Register callbacks
    glutDisplayFunc(draw_scene)   # draw one frame
    glutReshapeFunc(on_resize)    # window resized
    glutIdleFunc(draw_scene)      # keep redrawing (simple continuous render loop)

    glutMainLoop()  # hand control to GLUT (runs until window is closed)


if __name__ == "__main__":
    main()