from __future__ import annotations
import argparse
from src.chatbot.faq_model import FAQModel

def main():
    parser = argparse.ArgumentParser(description="Train TF-IDF FAQ model.")
    parser.add_argument('--csv', default='data/faqs.csv', help='Path to FAQs CSV')
    parser.add_argument('--models', default='models', help='Folder to save model files')
    args = parser.parse_args()

    print(f"Training FAQ model from {args.csv} ...")
    model = FAQModel.train_from_csv(args.csv)
    model.save(args.models)
    print(f"Saved vectorizer & matrix to {args.models}/")

if __name__ == '__main__':
    main()
