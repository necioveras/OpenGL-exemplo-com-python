import OpenGL.GL as gl
import OpenGL.GLUT as glut


def display():
  glut.glutSwapBuffers()
  gl.glClear(gl.GL_COLOR_BUFFER_BIT)
  gl.glShadeModel(gl.GL_FLAT)
  gl.glBegin(gl.GL_TRIANGLES)
  gl.glColor3f(1.0, 0.0, 0.0)
  gl.glVertex3f(-0.9, -0.5, 0.0)
  gl.glColor3f(-0.1, 1.0, 0.0)
  gl.glVertex3f(-0.9, 0.5, 0.0)
  gl.glColor3f(0.0, 0.0, 2.0)
  gl.glVertex3f(-0.1, -0.5, 0.0)
  gl.glEnd()

  gl.glShadeModel(gl.GL_SMOOTH)
  gl.glBegin(gl.GL_TRIANGLES)
  gl.glColor3f(1.0, 0.0, 0.0)
  gl.glVertex3f(0.1, -0.5, 0.0)
  gl.glColor3f(0.0, 1.0, 0.0)
  gl.glVertex3f(0.1, 0.5, 0.0)
  gl.glColor3f(0.0, 0.0, 1.0)
  gl.glVertex3f(0.9, -0.5, 0.0)
  gl.glEnd()
  gl.glFlush()


glut.glutInit()
glut.glutInitDisplayMode(0)
glut.glutCreateWindow('Hello world!')
glut.glutReshapeWindow(512, 512)
glut.glutDisplayFunc(display)
glut.glutMainLoop()
