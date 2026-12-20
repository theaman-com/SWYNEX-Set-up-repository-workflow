FROM python:3.11-slim

WORKDIR /app

# Copy only supplied practice data and validation script
COPY practice-data.csv .
COPY mock-input.json .
COPY tests/validate_pipeline.py ./tests/validate_pipeline.py

# Run the validation script inside the container
CMD ["python", "tests/validate_pipeline.py"]
