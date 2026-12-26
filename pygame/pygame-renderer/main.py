import pygame
import numpy as np

SCREEN_SIZE = (800, 600)
SCREEN = pygame.display.set_mode(SCREEN_SIZE)
BACKGROUND_COLOR = (0, 0, 0)


class Camera():
    def __init__(self):
        self.x = 0
        self.y = 0
        self.z = 0

        self.speed = 0.01


def read_obj(file_path):
    vertices_list = []
    faces_list = []
    with open(file_path, "r") as file:
        for line in file:
            point = ()
            if line[0] == "v":
                line = line[2:]
                point = [float(number) for number in line.rstrip().split(" ")]
                vertices_list.append(point)
            if line[0] == "f":
                line = line[2:]
                # Solo coge la coordenada, ignora normales y indices
                face = [int(face[0]) for face in line.rstrip().split(" ")]
                if len(face) > 3:
                    face.pop()
                faces_list.append(face)
    # print(f"{vertices_list}\n{faces_list}")
    return vertices_list, faces_list


def project_model(vertices, faces, focal_length, screen_size, camera):
    projected_polygons = []
    for face in faces:
        print(f"face: {face}")
        triangle = []
        for vertex_index in face:
            # print(f"vertex index: {vertex_index}, len face: {len(face)}")
            vertex = vertices[vertex_index]

            vertex = (vertex[0] - camera.x, vertex[1] - camera.y, vertex[2] - camera.z)

            z = max(vertex[0], 0.1)

            # x / z * focal_length + posicion
            projected_x = vertex[0] / z * focal_length + screen_size[0] / 2
            projected_y = vertex[1] / z * focal_length + screen_size[1] / 2

            triangle.append((projected_x, projected_y))

        projected_polygons.append(triangle)

    return projected_polygons


def render_polygon(surface, color, polygon):
    pygame.draw.polygon(surface, color, polygon, 1)


FOV = 70
FOCAL_LENGTH = (SCREEN_SIZE[1]/2) / np.tan(np.radians(FOV / 2))
# FOCAL_LENGTH = 571

vertices_list, faces_list = read_obj("cube.obj")

vertices = [(-0.5, 0.5, 1.0), (-0.5, -0.5, 1.0), (-0.5, 0.5, 0.0), (-0.5, -0.5, 0.0),
            (0.5, -0.5, 1.0), (0.5, 0.5, 1.0), (0.5, -0.5, 0.0), (0.5, 0.5, 0.0)]
faces = [[0, 2, 1], [2, 3, 1], [4, 6, 5], [6, 7, 5], [4, 5, 1], [5, 0, 1], [
    7, 6, 2], [6, 3, 2], [5, 7, 0], [7, 2, 0], [1, 3, 4], [3, 6, 4]]


camera = Camera()


running = True
clock = pygame.time.Clock()
FPS = 60

while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_w]:
        camera.z += camera.speed

    if keys[pygame.K_s]:
        camera.z -= camera.speed

    if keys[pygame.K_a]:
        camera.x -= camera.speed

    if keys[pygame.K_d]:
        camera.x += camera.speed

    if keys[pygame.K_SPACE]:
        camera.y -= camera.speed

    if keys[pygame.K_LSHIFT]:
        camera.y += camera.speed

    SCREEN.fill(BACKGROUND_COLOR)

    polygons = project_model(vertices_list, faces_list, FOCAL_LENGTH, SCREEN_SIZE, camera)
    # polygons = project_model(vertices, faces, FOCAL_LENGTH, SCREEN_SIZE, camera)

    for polygon in polygons:
        render_polygon(SCREEN, (255, 0, 0), polygon)

    pygame.display.flip()

pygame.quit()
