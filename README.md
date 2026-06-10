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
<img width="579" height="269" alt="image" src="https://github.com/user-attachments/assets/92d1f8a1-7720-4000-a2b8-aee5ba9ba6b6" />



---

# How to Set Up and Run

## 1. Clone the Repository

```bash
git clone <repository-url>
cd handwritten-character-recognition
```

## 2. Create Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Train the Model

```bash
python src/train.py
```

## 5. Launch the Web App

```bash
streamlit run app/app.py
```

Open:

http://localhost:8501

## Quick Test

```bash
python src/predict.py path/to/image.png
```

# Results

- Test Accuracy: ~99%
- Trained for 5 epochs
- Model saved as `models/cnn_model.h5`

# Technologies Used

- Python
- TensorFlow / Keras
- OpenCV
- Streamlit
- NumPy
- Pillow


Made with ❤️ for learning and experimenting.
Feel free to fork, improve, or use it in your own projects!
