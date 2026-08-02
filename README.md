# ❤️ Heart Disease Prediction using Machine Learning

## 📌 Project Overview

This project is a **Machine Learning-based Heart Disease Prediction System** that predicts whether a patient is likely to have heart disease based on clinical and medical parameters.

The application is built using **Python**, **Scikit-learn**, and **Streamlit**, providing an easy-to-use web interface for prediction.

---

## 🚀 Features

* Predicts the likelihood of heart disease
* User-friendly Streamlit web application
* Fast and accurate predictions
* Simple medical data input form
* Real-time prediction results

---

## 🛠️ Technologies Used

* Python
* NumPy
* Scikit-learn
* Joblib
* Streamlit

---

## 📊 Input Features

The model uses the following medical features:

| Feature                 | Description                           |
| ----------------------- | ------------------------------------- |
| Age                     | Age of the patient                    |
| Sex                     | Male / Female                         |
| Chest Pain Type         | Type of chest pain                    |
| Blood Pressure          | Resting blood pressure                |
| Cholesterol             | Serum cholesterol                     |
| Fasting Blood Sugar     | Blood sugar > 120 mg/dl               |
| Resting ECG             | Electrocardiographic results          |
| Maximum Heart Rate      | Maximum heart rate achieved           |
| Exercise Angina         | Exercise-induced angina               |
| ST Depression           | Oldpeak value                         |
| Slope                   | Slope of the peak exercise ST segment |
| Number of Major Vessels | Number of major vessels (0–3)         |
| Thallium Test           | Thalassemia result                    |

---

## 🧠 Machine Learning Model

The project uses a trained Machine Learning model saved as:

* `model.pkl`

The model predicts whether heart disease is present based on patient information.

---

## 📂 Project Structure

```
Heart_Disease_Prediction/
│
├── app.py
├── model.pkl
├── requirements.txt
├── README.md
└── dataset.csv
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Heart-Disease-Prediction.git
```

Move into the project folder:

```bash
cd Heart-Disease-Prediction
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 📈 Output

The application predicts one of the following:

* ✅ No Heart Disease Detected
* ⚠️ Heart Disease Detected

---

## ⚠️ Disclaimer

This project is intended **only for educational and research purposes**. It is **not a substitute for professional medical advice, diagnosis, or treatment**. Always consult a qualified healthcare professional for medical decisions.

---

## 👩‍💻 Author

**Ramsha Noreen**

Machine Learning Enthusiast

GitHub:    [text](https://github.com/ramshanoreen78-pixel)

LinkedIn: https://www.linkedin.com/in/ramsha-noreen-591159422/
---

## ⭐ Future Improvements

* Prediction probability score
* Interactive visualizations
* Model comparison
* Improved user interface
* PDF report generation
* Cloud deployment
* Feature importance visualization

---

## 📜 License

This project is licensed under the MIT License.
