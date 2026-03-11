from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math

# Function to draw a circle
def draw_circle(cx, cy, r, num_segments):
    glBegin(GL_POLYGON)
    for i in range(num_segments):
        theta = 2.0 * math.pi * i / num_segments
        x = r * math.cos(theta)
        y = r * math.sin(theta)
        glVertex2f(x + cx, y + cy)
    glEnd()

def display():
    # Clear the screen
    glClearColor(0.0, 0.0, 0.0, 1.0)
    glClear(GL_COLOR_BUFFER_BIT)

    # --- DRAW TRIANGLE (Red) ---
    # Positioned on the Left
    glColor3f(1.0, 0.0, 0.0) 
    glBegin(GL_TRIANGLES)
    glVertex2f(-0.9, -0.5) # Bottom Left
    glVertex2f(-0.6,  0.5) # Top
    glVertex2f(-0.3, -0.5) # Bottom Right
    glEnd()

    # --- DRAW CIRCLE (Blue) ---
    # Positioned in the Center
    glColor3f(0.0, 0.0, 1.0)
    draw_circle(0.0, 0.0, 0.25, 100) # Center(0,0), Radius 0.25

    # --- DRAW RECTANGLE (Green) ---
    # Positioned on the Right
    glColor3f(0.0, 1.0, 0.0) 
    glBegin(GL_QUADS)
    glVertex2f(0.4, -0.3) # Bottom Left
    glVertex2f(0.9, -0.3) # Bottom Right
    glVertex2f(0.9,  0.3) # Top Right
    glVertex2f(0.4,  0.3) # Top Left
    glEnd()

    glFlush()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_SINGLE | GLUT_RGB)
    glutInitWindowSize(800, 600)
    glutInitWindowPosition(100, 100)
    glutCreateWindow(b"OpenGL Shapes with Space")
    glutDisplayFunc(display)
    glutMainLoop()

if __name__ == "__main__":
    main()