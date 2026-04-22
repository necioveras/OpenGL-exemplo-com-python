import OpenGL.GL as gl
import OpenGL.GLUT as glut


def draw():
    gl.glClear(gl.GL_COLOR_BUFFER_BIT)
    gl.glFlush()


glut.glutInit()
glut.glutInitDisplayMode(0)
glut.glutCreateWindow("Exemplo de janela com OpenGL - Necio")
glut.glutReshapeWindow(512, 512)
glut.glutDisplayFunc(draw)
glut.glutMainLoop()
