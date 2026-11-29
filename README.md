# Iris Streamlit App: Deliveries 3 & 4

## Delivery 3: Docker

```bash
docker build -t iris-streamlit .
docker run -p 8501:8501 iris-streamlit
```
Open http://localhost:8501, enter 4 measurements, click **Predict**.

Questions you may be asked:
- **Image vs container:** the image is the packaged result of `docker build` (code, Python, packages, model). A container is a running instance of that image. One image can run as many containers.
- **The final `.`:** the build context. Docker can only COPY files from this directory, which is the project root.
- **Why model.joblib is inside the image:** the app only loads the model and never trains it. Without the file, `predict.py` crashes on startup. The image has to be self-contained.
- **`-p 8501:8501`:** HOST_PORT:CONTAINER_PORT. It publishes the container's port 8501 on your machine's port 8501. `EXPOSE` alone only documents the port.
- **`--server.address=0.0.0.0`:** Streamlit listens on all container interfaces, not only on the container's own localhost.

## Delivery 4: GitHub Actions + GHCR

Run the test locally:
```bash
pip install -r requirements-dev.txt
python -m pytest
```

Workflow: `.github/workflows/ci.yml`. It runs on every push and goes through:
checkout → set up Python 3.10 → install deps → pytest → docker build → login to GHCR → push.

Published image: `ghcr.io/<owner>/iris-streamlit:latest`, plus a tag for each commit SHA.

Questions you may be asked:
- **What starts the workflow:** `on: push`, so every push to any branch.
- **What the test checks:** `predict([5.1, 3.5, 1.4, 0.2])` loads the model and returns one of `Setosa / Versicolor / Virginica`. Our `predict()` returns a species name, so the test checks names. It does not measure accuracy.
- **Why test before publishing:** the steps run in order and a failed step stops the job. Broken code therefore never reaches the registry.
- **Permission to push:** `permissions: packages: write` plus the automatic `GITHUB_TOKEN`, used by `docker/login-action`. There are no passwords in the file.
