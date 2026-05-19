import pandas as pd

df = pd.read_csv(r'C:\Users\61416\Downloads\archive\netflix_titles.csv')
df.head()
df.info()
df['date_added'] = (
    df['date_added']
    .astype(str)
    .str.strip()
)
df['date_added'] = pd.to_datetime(
    df['date_added'])
df['year_added'] = df['date_added'].dt.year
df.info()