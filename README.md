# Diabetes Detection System

A machine learning-powered web application that predicts the likelihood of diabetes based on patient health metrics. Built with Flask and scikit-learn.

## 🎯 Overview

This project implements a diabetes prediction system using a Random Forest Classifier. Users can input their health parameters through a user-friendly web interface and receive instant predictions about their diabetes risk.

## ✨ Features

- **Machine Learning Model**: Random Forest Classifier trained on diabetes dataset
- **Interactive Web Interface**: Clean and responsive design using Bootstrap
- **Real-time Predictions**: Instant results based on user input
- **Data Preprocessing**: Automated feature scaling and encoding
- **User-friendly Forms**: Easy-to-use input fields with validation

## 📋 Health Parameters Used

The model considers the following health metrics:
- **Gender**: Male or Female
- **Age**: Patient's age in years
- **Hypertension**: Presence of high blood pressure (Yes/No)
- **Heart Disease**: History of heart disease (Yes/No)
- **Smoking History**: Smoking status (Never, Former, Current, etc.)
- **BMI**: Body Mass Index
- **HbA1c Level**: Hemoglobin A1c percentage
- **Blood Glucose Level**: Blood sugar level in mg/dL

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd diabetes_detection
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Train the model** (if model files are not present)
   ```bash
   python train_model.py
   ```
   This will generate:
   - `model.pkl`: Trained Random Forest model
   - `encoders.pkl`: Label encoders and scaler for preprocessing

## 💻 Usage

### Running the Application

1. **Start the Flask server**
   ```bash
   python app.py
   ```

2. **Access the application**
   - Open your web browser
   - Navigate to: `http://localhost:5001`

3. **Make predictions**
   - Fill in the form with patient health metrics
   - Click "Predict"
   - View the diabetes prediction result

## 📁 Project Structure

```
diabetes_detection/
│
├── app.py                  # Flask application (main entry point)
├── train_model.py          # Model training script
├── diabetes.csv            # Dataset for training
├── model.pkl              # Trained ML model (generated)
├── encoders.pkl           # Preprocessing encoders (generated)
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
│
├── templates/            # HTML templates
│   ├── index.html       # Home page with input form
│   └── result.html      # Prediction results page
│
└── static/              # Static files (CSS, JS, images)
```

## 🔧 Technical Details

### Model Architecture
- **Algorithm**: Random Forest Classifier
- **Features**: 8 input features (gender, age, hypertension, heart disease, smoking history, BMI, HbA1c level, blood glucose level)
- **Preprocessing**: 
  - Label Encoding for categorical variables (gender, smoking history)
  - Standard Scaling for numerical features (age, BMI, HbA1c, blood glucose)

### Technologies Used
- **Backend**: Flask (Python web framework)
- **Machine Learning**: scikit-learn
- **Data Processing**: pandas, NumPy
- **Frontend**: HTML5, CSS3, Bootstrap 5
- **Model Persistence**: pickle

## 📊 Model Training

The model is trained using the `train_model.py` script which:
1. Loads the diabetes dataset from `diabetes.csv`
2. Performs data preprocessing (encoding, scaling)
3. Trains a Random Forest Classifier
4. Saves the trained model and encoders to disk

To retrain the model with new data:
```bash
python train_model.py
```

## 🌐 API Endpoints

- `GET /` - Home page with input form
- `POST /predict` - Prediction endpoint that processes form data and returns results

## 📝 Input Validation

The application includes form validation to ensure:
- All required fields are filled
- Age is between 0-120 years
- BMI and other numerical values are within reasonable ranges
- Gender and smoking history are selected from predefined options

## ⚠️ Important Notes

- This system is for **educational purposes only** and should not be used as a substitute for professional medical advice
- Always consult with healthcare professionals for accurate diabetes diagnosis and treatment
- The model's accuracy depends on the quality and diversity of training data

## 🔮 Future Enhancements

- [ ] Add model performance metrics (accuracy, precision, recall, F1-score)
- [ ] Implement user authentication and history tracking
- [ ] Add data visualization for predictions
- [ ] Deploy to cloud platform (AWS, Heroku, etc.)
- [ ] Add API documentation with Swagger/OpenAPI
- [ ] Implement model retraining pipeline
- [ ] Add support for multiple ML models and comparison
- [ ] Create mobile-responsive PWA version

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the project
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is open source and available for educational purposes.

## 👥 Authors

- **Shraddha Tiwari** - Developer

## 🙏 Acknowledgments

- Dataset source: [Specify the source of your diabetes.csv dataset]
- scikit-learn documentation
- Flask documentation
- Bootstrap framework

## 📞 Contact

For questions or support, please open an issue in the repository.

---

**Disclaimer**: This application is a demonstration project and should not be used for actual medical diagnosis. Always seek professional medical advice for health concerns.
