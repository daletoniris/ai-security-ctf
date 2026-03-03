import cv2
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import os

# Entrenamos un modelo simple de KNN con características de color
def train_knn():
    # Características simuladas de dos clases (gatos y perros, por ejemplo)
    X_train = np.array([[0, 0, 255], [255, 255, 255], [100, 100, 100], [50, 50, 50]])
    y_train = np.array([0, 1, 1, 0])  # Etiquetas (0: clase 1, 1: clase 2)
    
    knn = KNeighborsClassifier(n_neighbors=3)
    knn.fit(X_train, y_train)
    
    return knn

# Cargar el clasificador
knn_classifier = train_knn()

# Función para clasificar una imagen
def classify_image(img_path):
    # Cargar la imagen y convertirla a espacio de color HSV para análisis de color
    img = cv2.imread(img_path)
    img_hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    
    # Extraer características básicas (por ejemplo, media de los colores)
    avg_color_per_row = np.average(img_hsv, axis=0)
    avg_color = np.average(avg_color_per_row, axis=0)
    
    # Usar el clasificador KNN para predecir la clase
    predicted_class = knn_classifier.predict([avg_color])
    
    return predicted_class[0]
