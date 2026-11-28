"""
AI Trainer: menu principal.
  Primero hay que desbloquear el sistema de seguridad.
  1 -> Modo basico (curl de biceps, flexion, sentadilla)
  2 -> Modo combinado (sentadilla + flexion)
  3 -> Modo competicion (2 jugadores, 1 minuto cada uno)
  q / ESC -> Salir

Uso:
  python main.py
"""

import cv2

import PostureModule as pm
import modos
from DrawModule import WINDOW_NAME, draw_screen, draw_fps
from security_system import run_security_system
import platform


import time

# CONFIGURACIÓN
SISTEMA_OPERATIVO = "windows"   # "mac" o "windows" 
CAMERA_INDEX = 0
WIDTH, HEIGHT = 1280, 720

MENU = ["AI TRAINER",
        "",
        "1 - Modo basico",
        "2 - Modo combinado (sentadilla + flexion)",
        "3 - Modo competicion (2 jugadores)",
        "q - Salir"]


def open_camera(camera_index: int = CAMERA_INDEX, width: int = WIDTH, height: int = HEIGHT) -> cv2.VideoCapture:
    """Abre la cámara con el backend adecuado para el sistema operativo.

    Args:
        camera_index: Índice de la cámara.
        width: Ancho deseado de la imagen.
        height: Alto deseado de la imagen.

    Returns:
        Cámara abierta.
    """
    system = platform.system()  # "Windows", "Darwin" (macOS) or "Linux"
    if system == "Windows":
        cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)
    elif system == "Darwin":
        cap = cv2.VideoCapture(camera_index, cv2.CAP_AVFOUNDATION)
    else:
        cap = cv2.VideoCapture(camera_index)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    return cap


def main():
    capture = open_camera()
    if not capture.isOpened():
        print(f"No se pudo abrir la cámara (índice {CAMERA_INDEX}).")
        return

    if run_security_system(capture):
        try:
            detector = pm.poseDetector()
            cv2.namedWindow(WINDOW_NAME, cv2.WINDOW_NORMAL)

            prev_time = time.time()

            while True:
                frame = modos.read_frame(capture)
                if frame is None:
                    print("No se recibe imagen (¿cámara desconectada?).")
                    break

                frame = draw_screen(frame, MENU)

                prev_time = draw_fps(frame, prev_time)

                cv2.imshow(WINDOW_NAME, frame)

                # Leer la opcion del menu
                key = cv2.waitKey(1) & 0xFF
                if key == ord("1"):
                    modos.modo_basico(capture, detector)
                elif key == ord("2"):
                    modos.modo_combinado(capture, detector)
                elif key == ord("3"):
                    modos.modo_competicion(capture, detector)
                elif key in (ord("q"), 27):
                    break
        except KeyboardInterrupt:
            pass
        finally:
            # Se libera la camara al salir del menu
            capture.release()
            cv2.destroyAllWindows()
    else:
        # Si no se desbloquea la seguridad, tambien se libera la camara
        capture.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()