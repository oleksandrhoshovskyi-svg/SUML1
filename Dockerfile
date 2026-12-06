# 1. Base image: same Python version used to train model.joblib (3.10)
FROM python:3.10-slim

# Links the GHCR package to this repository (shows up in the repo's Packages box)
LABEL org.opencontainers.image.source=https://github.com/oleksandrhoshovskyi-svg/SUML1

# 2. Working directory inside the image
WORKDIR /app

# 3. Install dependencies first (this layer is cached until requirements.txt changes)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 4. Copy the Streamlit app and the trained model
#    -> /app/app/app.py, /app/app/predict.py, /app/model.joblib
#    predict.py looks for the model one level above app/, i.e. /app/model.joblib
COPY app/ ./app/
COPY model.joblib .

# 5. Document the port Streamlit listens on
EXPOSE 8501

# 6. Start the app; 0.0.0.0 so it is reachable from outside the container
CMD ["streamlit", "run", "app/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
