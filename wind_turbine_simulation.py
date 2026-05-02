from OpenGL.GL import *
from OpenGL.GLUT import *
from OpenGL.GLU import *
import math
import sys
import random

width, height = 800, 600
blade_angle = 0.0
fog_density = 0.06
cam_angle_y = 30.0
cam_angle_x = 15.0
mouse_left = False
mouse_last_x, mouse_last_y = 0, 0

def setup_lighting():
    glEnable(GL_LIGHTING)
    glEnable(GL_LIGHT0)
    glEnable(GL_COLOR_MATERIAL)
    glColorMaterial(GL_FRONT, GL_AMBIENT_AND_DIFFUSE)
    
    glLightfv(GL_LIGHT0, GL_POSITION, [3.0, 6.0, 2.0, 1.0])
    glLightfv(GL_LIGHT0, GL_DIFFUSE, [1.0, 0.95, 0.8, 1.0])
    glLightfv(GL_LIGHT0, GL_AMBIENT, [0.25, 0.25, 0.3, 1.0])
    glLightfv(GL_LIGHT0, GL_SPECULAR, [0.7, 0.7, 0.7, 1.0])
    
    glMaterialfv(GL_FRONT, GL_SPECULAR, [0.5, 0.5, 0.5, 1.0])
    glMateriali(GL_FRONT, GL_SHININESS, 60)

def setup_fog():
    glEnable(GL_FOG)
    glFogi(GL_FOG_MODE, GL_EXP2)
    glFogfv(GL_FOG_COLOR, [0.7, 0.8, 0.7, 1.0])   
    glFogf(GL_FOG_DENSITY, fog_density)

def change_fog(delta):
    global fog_density
    fog_density = max(0.02, min(0.2, fog_density + delta))
    glFogf(GL_FOG_DENSITY, fog_density)
    print("Fog density:", fog_density)

def draw_tower():
    glColor3f(0.8, 0.8, 0.85)
    glPushMatrix()
    glTranslatef(0, 1.5, 0)
    glScalef(0.4, 3.0, 0.4)
    glutSolidCube(1.0)
    glPopMatrix()

def draw_blade():
    glColor3f(0.9, 0.9, 1.0)
    glBegin(GL_QUADS)
    glVertex3f(0.1, 0.05, 0)
    glVertex3f(1.2, 0.08, 0)
    glVertex3f(1.2, -0.05, 0)
    glVertex3f(0.1, -0.05, 0)
    glEnd()
   
    glColor3f(1.0, 0.4, 0.2)
    glBegin(GL_QUADS)
    glVertex3f(1.1, 0.06, 0)
    glVertex3f(1.4, 0.0, 0)
    glVertex3f(1.4, -0.03, 0)
    glVertex3f(1.1, -0.02, 0)
    glEnd()

def draw_rotor():
    glPushMatrix()
    glTranslatef(0, 3.0, 0)
    glRotatef(blade_angle, 0, 0, 1)      
    for i in range(3):
        glPushMatrix()
        glRotatef(i * 120, 0, 0, 1)
        draw_blade()
        glPopMatrix()

    glColor3f(0.7, 0.7, 0.6)
    glutSolidSphere(0.18, 16, 16)
    glPopMatrix()

def draw_hill():
    glColor3f(0.4, 0.7, 0.3)
    glPushMatrix()
    glTranslatef(0, -0.5, 0)
    glBegin(GL_TRIANGLE_FAN)
    glVertex3f(0, 0, 0)
    for i in range(0, 37):
        ang = math.radians(i * 10)
        x = 5.0 * math.cos(ang)
        z = 5.0 * math.sin(ang)
        glVertex3f(x, -0.6, z)
    glEnd()
    glPopMatrix()
    glDisable(GL_LIGHTING)
    glColor3f(0.3, 0.5, 0.2)
    glPointSize(2)
    glBegin(GL_POINTS)
    for _ in range(300):
        x = (random.random() - 0.5) * 8
        z = (random.random() - 0.5) * 8
        if x*x + z*z < 20:
            glVertex3f(x, -0.55, z)
    glEnd()
    glEnable(GL_LIGHTING)

def display():
    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glLoadIdentity()
    
    cam_x = 6 * math.sin(math.radians(cam_angle_y)) * math.cos(math.radians(cam_angle_x))
    cam_y = 2 + 3 * math.sin(math.radians(cam_angle_x))
    cam_z = 6 * math.cos(math.radians(cam_angle_y)) * math.cos(math.radians(cam_angle_x))
    gluLookAt(cam_x, cam_y, cam_z, 0, 1.8, 0, 0, 1, 0)
    
    draw_hill()
    draw_tower()
    draw_rotor()
    
    glutSwapBuffers()

def timer(value):
    global blade_angle
    blade_angle += 3.0      
    if blade_angle > 360:
        blade_angle -= 360
    glutPostRedisplay()
    glutTimerFunc(16, timer, 0)

def reshape(w, h):
    glViewport(0, 0, w, h)
    glMatrixMode(GL_PROJECTION)
    glLoadIdentity()
    gluPerspective(45, w/float(h), 0.3, 20.0)
    glMatrixMode(GL_MODELVIEW)

def keyboard(key, x, y):
    if key == b'+' or key == b'=':
        change_fog(0.01)
    elif key == b'-':
        change_fog(-0.01)
    elif key == b'q' or key == b'\x1b':
        sys.exit(0)

def mouse_button(button, state, x, y):
    global mouse_left, mouse_last_x, mouse_last_y
    if button == GLUT_LEFT_BUTTON:
        mouse_left = (state == GLUT_DOWN)
        mouse_last_x, mouse_last_y = x, y

def mouse_motion(x, y):
    global cam_angle_y, cam_angle_x, mouse_last_x, mouse_last_y, mouse_left
    if mouse_left:
        dx = x - mouse_last_x
        dy = y - mouse_last_y
        cam_angle_y += dx * 0.5
        cam_angle_x += dy * 0.3
        if cam_angle_x > 50: cam_angle_x = 50
        if cam_angle_x < 0: cam_angle_x = 0
        mouse_last_x, mouse_last_y = x, y
        glutPostRedisplay()

def main():
    glutInit()
    glutInitDisplayMode(GLUT_DOUBLE | GLUT_RGB | GLUT_DEPTH)
    glutInitWindowSize(width, height)
    glutCreateWindow(b"3D Simulation: Spinning Wind Turbine (Only Blades)")
    
    glClearColor(0.5, 0.7, 0.9, 1.0)   
    glEnable(GL_DEPTH_TEST)
    glEnable(GL_NORMALIZE)
    setup_lighting()
    setup_fog()
    
    glutDisplayFunc(display)
    glutReshapeFunc(reshape)
    glutKeyboardFunc(keyboard)
    glutMouseFunc(mouse_button)
    glutMotionFunc(mouse_motion)
    glutTimerFunc(0, timer, 0)
    
    glutMainLoop()

if __name__ == "__main__":
    main()