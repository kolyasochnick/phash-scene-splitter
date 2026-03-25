import cv2 as cv


class Reader:
    def __init__(self, path, resize=(32, 32)): # Получаем путь к видео и размер для изменения кадров
        self.cap = cv.VideoCapture(path)
        self.resize = resize
        self.fps = self.cap.get(cv.CAP_PROP_FPS)

    def read(self):
        idx = 0 # Номер кадра
        while self.cap.isOpened():
            ret, frame = self.cap.read() # Читаем кадр
            if not ret: # Если кадр не прочитан, значит видео закончилось
                print('End of video')
                break

            gray = cv.cvtColor(frame, cv.COLOR_BGR2GRAY) 
            small = cv.resize(gray, self.resize)

            timestamp = idx / self.fps if self.fps else 0.0 # Вычисляем временную метку кадра

            yield idx, timestamp, small 
            idx += 1

        self.cap.release()