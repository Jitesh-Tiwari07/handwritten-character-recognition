import tensorflow as tf
import numpy as np
from PIL import Image
import sys

def predict_digit(image_path, model_path='models/mnist_cnn.h5'):
    model = tf.keras.models.load_model(model_path)
    
    img = Image.open(image_path).convert('L')
    img = img.resize((28, 28))
    img_array = np.array(img).reshape(1, 28, 28, 1).astype('float32') / 255
    
    prediction = model.predict(img_array)
    predicted_digit = np.argmax(prediction)
    confidence = np.max(prediction)
    
    print(f'Predicted digit: {predicted_digit} with confidence: {confidence:.4f}')
    return predicted_digit, confidence

if __name__ == "__main__":
    if len(sys.argv) > 1:
        predict_digit(sys.argv[1])
    else:
        print("Usage: python predict.py <image_path>")