# Handwritten Digit Recognizer

A simple but effective deep learning project that can recognize handwritten digits (0-9) from images. Built using CNN and the famous MNIST dataset.

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![TensorFlow](https://img.shields.io/badge/TensorFlow-FF6F00?style=for-the-badge&logo=tensorflow&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

## About the Project

This project was made as part of learning image classification with deep learning. It uses a Convolutional Neural Network to identify handwritten digits with very good accuracy.

The web app lets you upload any handwritten digit image and see the prediction instantly.

---

## Features

- CNN model trained on MNIST dataset
- Achieved **98.9%** test accuracy
- Clean and easy-to-use Streamlit web interface
- Command line support for quick testing
- Well-structured and easy to understand code

---

## Project Structure
handwritten-character-recognition/
├── src/
│   ├── model.py          # Model architecture
│   ├── train.py          # Training script
│   └── predict.py        # CLI prediction tool
├── models/               # Trained model (generated after training)
├── app.py                # Web demo
├── requirements.txt
├── README.md
└── .gitignore


---

## How to Set Up and Run

### 1. Clone the repo
```bash
git clone  https://github.com/Jitesh-Tiwari07/handwritten-character-recognition.git
cd handwritten-character-recognition
2. Create and activate virtual environment
Bashpython -m venv venv
venv\Scripts\activate     # For Windows
3. Install dependencies
Bashpip install -r requirements.txt
4. Train the model
Bashpython src/train.py
5. Launch the web app
Bashstreamlit run app.py
Open your browser and go to http://localhost:8501
Quick Test (Command Line)
After training, you can test single images using:
Bashpython src/predict.py path/to/your/digit_image.png

Results

Test Accuracy: 98.90%
Trained for 5 epochs
Model saved as models/mnist_cnn.h5

Technologies

Python
TensorFlow / Keras
Streamlit
NumPy & Pillow


Made with ❤️ for learning and experimenting.
Feel free to fork, improve, or use it in your own projects!
