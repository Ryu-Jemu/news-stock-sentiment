import pandas as pd
from transformers import AutoTokenizer, AutoModelForSequenceClassification
import torch
from tqdm import tqdm

# ====== Config ======
INPUT_CSV = "crawled_news.csv"
OUTPUT_DAILY_CSV = "sentiment_daily.csv"

MODEL_NAME = "beomi/KcELECTRA-base-v2022"
MAX_LENGTH = 128
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"
# ====================


def load_model(model_name: str):
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSequenceClassification.from_pretrained(model_name)
    model.to(DEVICE)
    model.eval()
    return tokenizer, model


@torch.no_grad()
def infer_sentiment_scores(tokenizer, model, text: str):
    """Return (negative_score, positive_score) for a single text.

    NOTE: This project assumes the classifier has 2 labels (neg/pos).
    """
    inputs = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=MAX_LENGTH,
        padding="max_length",
    )
    inputs = {k: v.to(DEVICE) for k, v in inputs.items()}
    outputs = model(**inputs)
    probs = torch.nn.functional.softmax(outputs.logits, dim=1)[0].detach().cpu().tolist()
    # probs[0] = negative, probs[1] = positive (assumption)
    return probs[0], probs[1]


def main():
    news_df = pd.read_csv(INPUT_CSV)
    tokenizer, model = load_model(MODEL_NAME)

    neg_scores = []
    pos_scores = []

    for text in tqdm(news_df["content"].fillna("").astype(str), desc="Sentiment inference"):
        try:
            neg, pos = infer_sentiment_scores(tokenizer, model, text)
        except Exception:
            neg, pos = 0.0, 0.0
        neg_scores.append(neg)
        pos_scores.append(pos)

    news_df["negative_score"] = neg_scores
    news_df["positive_score"] = pos_scores

    # sentiment_diff: (pos - neg) amplified (original code * 10000)
    news_df["sentiment_diff"] = (news_df["positive_score"] - news_df["negative_score"]) * 10000

    news_df["Date"] = pd.to_datetime(news_df["date"], errors="coerce")
    sentiment_daily = news_df.groupby(news_df["Date"].dt.date)["sentiment_diff"].mean().reset_index()
    sentiment_daily.rename(columns={"Date": "Date"}, inplace=True)

    print("Positive Score Mean:", float(news_df["positive_score"].mean()))
    print("Negative Score Mean:", float(news_df["negative_score"].mean()))
    print("Sentiment Diff Mean:", float(news_df["sentiment_diff"].mean()))

    sentiment_daily.to_csv(OUTPUT_DAILY_CSV, index=False, encoding="utf-8-sig")
    print(f"Saved daily sentiment to {OUTPUT_DAILY_CSV}")


if __name__ == "__main__":
    main()
