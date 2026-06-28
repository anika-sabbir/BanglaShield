import pandas as pd
import re


df = pd.read_csv("data/bangla_hate.csv")

print("Before cleaning:", df.shape)


def clean_text(text):
   
    text = re.sub(r'http\S+', '', text)
    
    text = re.sub(r'@\w+', '', text)
    
    text = re.sub(r'[^\u0980-\u09FF\s]', '', text)
    
    text = re.sub(r'\s+', ' ', text).strip()
    return text


df['clean_text'] = df['sentence'].astype(str).apply(clean_text)


df = df[df['clean_text'].str.len() > 0]

print("After cleaning:", df.shape)
print(df[['sentence', 'clean_text']].head())


df.to_csv("data/bangla_clean.csv", index=False)
print("Cleaned data saved!")