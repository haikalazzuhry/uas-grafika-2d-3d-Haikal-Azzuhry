import pygame
from pygame.locals import *
from OpenGL.GL import *
from OpenGL.GLU import *

# ===================== INIT =====================
pygame.init()
display = (900, 600)
pygame.display.set_mode(display, DOUBLEBUF | OPENGL)
pygame.display.set_caption("UAS Grafika Komputer - 3D & 2D")

gluPerspective(45, display[0] / display[1], 0.1, 50.0)
glTranslatef(0.0, 0.0, -10)

# ===================== VARIABEL 3D =====================
cube_pos = [-3.0, 0.0, 0.0]
cube_rot = [0.0, 0.0, 0.0]
cube_scale = 1.0

# ===================== VARIABEL 2D =====================
square_pos = [3.0, 0.0]
square_rot = 0.0
square_scale = 1.0
shear_x = 0.0
reflect_x = 1

# ===================== DATA KUBUS =====================
vertices = (
    (1, -1, -1), (1, 1, -1), (-1, 1, -1), (-1, -1, -1),
    (1, -1, 1), (1, 1, 1), (-1, -1, 1), (-1, 1, 1)
)

edges = (
    (0,1),(1,2),(2,3),(3,0),
    (4,5),(5,7),(7,6),(6,4),
    (0,4),(1,5),(2,7),(3,6)
)

def draw_cube():
    glLineWidth(3)               # Garis lebih tebal
    glBegin(GL_LINES)
    glColor3f(0.4, 0.4, 0.4)     # Abu-abu gelap
    for edge in edges:
        for vertex in edge:
            glVertex3fv(vertices[vertex])
    glEnd()

# ===================== PERSEGI 2D =====================
def draw_square():
    glBegin(GL_QUADS)
    glColor3f(0.0, 1.0, 0.0)
    glVertex2f(-1, -1)
    glVertex2f(1, -1)
    glVertex2f(1, 1)
    glVertex2f(-1, 1)
    glEnd()

# ===================== LOOP =====================
clock = pygame.time.Clock()
running = True

while running:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # ===== KONTROL KUBUS 3D (W A S D Q E R T Y F G) =====
    if keys[K_a]: cube_pos[0] -= 0.05
    if keys[K_d]: cube_pos[0] += 0.05
    if keys[K_w]: cube_pos[1] += 0.05
    if keys[K_s]: cube_pos[1] -= 0.05
    if keys[K_q]: cube_pos[2] += 0.05
    if keys[K_e]: cube_pos[2] -= 0.05

    if keys[K_r]: cube_rot[0] += 2
    if keys[K_t]: cube_rot[1] += 2
    if keys[K_y]: cube_rot[2] += 2

    if keys[K_f]: cube_scale += 0.02
    if keys[K_g]: cube_scale = max(0.2, cube_scale - 0.02)

    # ===== KONTROL PERSEGI 2D (I J K L U O P H N) =====
    if keys[K_j]: square_pos[0] -= 0.05
    if keys[K_l]: square_pos[0] += 0.05
    if keys[K_i]: square_pos[1] += 0.05
    if keys[K_k]: square_pos[1] -= 0.05

    if keys[K_u]: square_rot += 2
    if keys[K_o]: square_scale += 0.02
    if keys[K_p]: square_scale = max(0.2, square_scale - 0.02)

    if keys[K_h]: shear_x += 0.01
    if keys[K_n]: reflect_x *= -1

    glClear(GL_COLOR_BUFFER_BIT | GL_DEPTH_BUFFER_BIT)
    glEnable(GL_DEPTH_TEST)

    # ===== DRAW KUBUS 3D (KIRI) =====
    glPushMatrix()
    glTranslatef(cube_pos[0], cube_pos[1], cube_pos[2])
    glRotatef(cube_rot[0], 1, 0, 0)
    glRotatef(cube_rot[1], 0, 1, 0)
    glRotatef(cube_rot[2], 0, 0, 1)
    glScalef(cube_scale, cube_scale, cube_scale)
    draw_cube()
    glPopMatrix()

    # ===== DRAW PERSEGI 2D (KANAN) =====
    glDisable(GL_DEPTH_TEST)
    glPushMatrix()
    glTranslatef(square_pos[0], square_pos[1], 0)
    glRotatef(square_rot, 0, 0, 1)
    glScalef(square_scale * reflect_x, square_scale, 1)

    shear_matrix = [
        1, shear_x, 0, 0,
        0, 1,       0, 0,
        0, 0,       1, 0,
        0, 0,       0, 1
    ]
    glMultMatrixf(shear_matrix)

    draw_square()
    glPopMatrix()
    glEnable(GL_DEPTH_TEST)

    pygame.display.flip()

pygame.quit()

# py -3.12 "C:\Users\hp\Documents\Uas\uas_grafika_2D_3D.py"
