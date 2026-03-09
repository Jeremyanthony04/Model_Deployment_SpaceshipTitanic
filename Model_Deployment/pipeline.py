from data_ingestion import ingest_data
from pre_processing import preprocess_data
from train import train_model
from evaluation import evaluate_model


def run_pipeline():
    print("Starting pipeline...")

    ingest_data()
    preprocess_data()
    train_model()
    evaluate_model()

    print("Pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()