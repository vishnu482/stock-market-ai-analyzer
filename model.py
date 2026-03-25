import tensorflow as tf
import cv2
import numpy as np

model = tf.keras.models.load_model("chart_model.h5")

labels = ["BUY","WAIT","SELL"]

def analyze_chart(image_path):

    img = cv2.imread(image_path)
    img = cv2.resize(img,(224,224))

    img = img/255.0
    img = np.reshape(img,(1,224,224,3))

    prediction = model.predict(img)

    index = np.argmax(prediction)

    return labels[index]