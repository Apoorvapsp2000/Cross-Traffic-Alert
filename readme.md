Cross Traffic Alert (CTA) System




📘 Overview
The **Cross Traffic Alert (CTA)** System is an intelligent driver-assistance solution designed to detect and alert drivers when vehicles approach from the sides — especially while reversing or crossing intersections.  

This project uses **Computer Vision (OpenCV)** and **Machine Learning (Scikit-learn)** to:
- Detect vehicles from a live camera or video feed.
- Predict whether a **traffic alert** should be triggered based on distance, speed, and angle.
- Provide a simple **FastAPI backend** for model predictions.

---

## 🗂️ Project Structure
cross/
│── api.py # FastAPI backend for alert prediction
│── cta.py # Main real-time detection script (OpenCV)
│── train_cta_model.py # Model training script
│── cta_model.pkl # Trained ML model file
│── cta_data.csv # Dataset for training
│── haarcascade_car.xml # Pre-trained car detection file
│── run_api.py # Runs the FastAPI app
│── video_test.mp4 # Sample input video
│── README.md # Documentation file

yaml
1.Copy code

---

2. ⚙️ Requirements

Install the dependencies using pip:

3.bash
pip install -r requirements.txt
If there’s no requirements.txt, you can install manually:

4.bash
Copy code
pip install opencv-python fastapi uvicorn scikit-learn joblib pandas

5.📊 Dataset
The dataset cta_data.csv contains vehicle approach data:

distance (m)	velocity (km/h)	angle (°)	alert
120	30	10	0
90	40	15	1
200	20	5	0
75	50	20	1

distance: Distance of nearby vehicle

velocity: Speed of the vehicle

angle: Approach angle

alert: 1 = Warning, 0 = Safe

6.🧠 Model Training (train_cta_model.py)
The model uses Logistic Regression to classify situations as Safe or Alert.

7.bash
Copy code
   -- python train_cta_model.py
This will:

  --Train the model using cta_data.csv

  --Save the trained model as cta_model.pkl

8.🌐 API Service (api.py)
You can host the model as a REST API using FastAPI.

9.Run the API:

10.bash
Copy code
  --python run_api.py
11.Then open your browser:
👉 http://127.0.0.1:8000/docs

Example API request:

12.json
Copy code
{
  "distance": 80,
  "velocity": 45,
  "angle": 12
}
Example response:

json
Copy code
{
  "action": "ALERT 🚨"
}
13.🎥 Real-Time Detection (cta.py)
This script uses OpenCV and haarcascade_car.xml to:

Detect vehicles from live or recorded video.

Trigger alert messages if a vehicle enters a danger zone.

Run it:

14.bash
Copy code
python cta.py
15.🧩 How It Works
Vehicle Detection: OpenCV identifies moving vehicles in the camera view.

Data Extraction: Distance, velocity, and angle are estimated (simulated or measured).

Model Prediction: ML model predicts if an alert should be issued.

Alert Display: The system displays warning visuals and/or sound alerts.

16.🚀 Future Enhancements
Upgrade detection model to YOLOv8 / SSD for higher accuracy.

Integrate ultrasonic or radar sensors for real-world distance measurement.

Add mobile or IoT notifications.

Deploy backend API on cloud (AWS/GCP/Azure).

17.🧑‍💻 Tech Stack
Python 3.10+

OpenCV

FastAPI

Scikit-learn

Joblib

Pandas

18.📄 License
This project is licensed under the MIT License.
You are free to use and modify it for academic or research purposes.

19.🙌 Acknowledgment
Developed as part of a Computer Vision & ML project demonstrating real-world automotive safety systems.

20.yaml
Copy code

---

Would you like me to include a **requirements.txt** file (auto-generated for your project) along with this README?





