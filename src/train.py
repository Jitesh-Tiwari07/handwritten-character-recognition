import tensorflow as tf
import numpy as np
from tensorflow.keras.datasets import mnist
import os
from model import create_cnn_model

# Load data
(train_images, train_labels), (test_images, test_labels) = mnist.load_data()

# Preprocess
train_images = train_images.reshape((60000, 28, 28, 1)).astype('float32') / 255
test_images = test_images.reshape((10000, 28, 28, 1)).astype('float32') / 255

# Create model
model = create_cnn_model()

# Train
history = model.fit(train_images, train_labels, epochs=5, batch_size=64, 
                   validation_split=0.1)

# Evaluate
test_loss, test_acc = model.evaluate(test_images, test_labels)
print(f'Test accuracy: {test_acc:.4f}')

# Save model
os.makedirs('models', exist_ok=True)
model.save('models/mnist_cnn.h5')
print('Model saved to models/mnist_cnn.h5')