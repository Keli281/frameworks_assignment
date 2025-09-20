# Import the installed tools
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter
from wordcloud import WordCloud
import os

# Create the media directory if it doesn't exist
os.makedirs('media', exist_ok=True)

# Load the data from the CSV file into a DataFrame called 'df'
df = pd.read_csv('metadata.csv')

# Print a message to confirm it worked
print("Data loaded successfully!")

# What the first 5 rows look like
print("First look at the data:")
print(df.head())

# How big this dataset is (rows, columns)
print("\nShape of the data (rows, columns):")
print(df.shape)

# Summary of the columns, their data types, and how many non-null values they have
print("\nData info:")
print(df.info())

# Missing values in some important columns
important_columns = ['title', 'abstract', 'publish_time', 'journal']
print("\nMissing values in important columns:")
print(df[important_columns].isnull().sum())

# Basic stats for numerical columns (like count, mean, min, max)
# 'include='all'' tries to get stats for text columns too, like unique values
print("\nBasic statistics:")
print(df.describe(include='all'))

# focus on papers that at least have a title and a publish time.
# create a new DataFrame 'df_clean' by dropping rows where 'title' or 'publish_time' is missing.
df_clean = df.dropna(subset=['title', 'publish_time']).copy()
print(f"Original size: {df.shape}")
print(f"Cleaned size: {df_clean.shape}")

# Convert the 'publish_time' column to a proper datetime format
# Errors='coerce' means if it can't convert a value, it will set it to NaN instead of crashing
df_clean['publish_time'] = pd.to_datetime(df_clean['publish_time'], errors='coerce')

# Extract the year from the datetime and put it in a new column
df_clean['publication_year'] = df_clean['publish_time'].dt.year

# confirm it works
print("\nFirst few years:")
print(df_clean['publication_year'].head())

# create a new column that counts words in the abstract
# .str.split().str.len() splits the text into words and counts them
# We fill NaN abstracts with an empty string first to avoid errors
df_clean['abstract_word_count'] = df_clean['abstract'].fillna('').str.split().str.len()

# Check the result
print("\nAbstract word count stats:")
print(df_clean['abstract_word_count'].describe())

# Count how many papers were published each year
# .value_counts() counts the unique values, .sort_index() sorts the result by year
papers_per_year = df_clean['publication_year'].value_counts().sort_index()

# Print the result
print("Number of papers published per year:")
print(papers_per_year)

# let's make a simple bar chart
plt.figure(figsize=(10, 6)) # Makes the chart a nice size
plt.bar(papers_per_year.index, papers_per_year.values)
plt.title('Number of COVID-19 Research Papers by Publication Year')
plt.xlabel('Year')
plt.ylabel('Number of Papers')
plt.xticks(papers_per_year.index) # Ensures every year gets a label on x-axis
plt.tight_layout() # Makes sure labels fit nicely
plt.savefig('media/papers_per_year.png') # Saves the chart to media folder
plt.show() # Displays the chart on your screen

# the top 10 most frequent journals in the dataset
top_journals = df_clean['journal'].value_counts().head(10)

print("Top 10 Journals by Publication Count:")
print(top_journals)

# Let's make a bar chart for this too. horizontal for easier reading.
plt.figure(figsize=(10, 8))
plt.barh(top_journals.index, top_journals.values)
plt.title('Top 10 Journals Publishing COVID-19 Research')
plt.xlabel('Number of Papers')
plt.tight_layout()
plt.savefig('media/top_journals.png')
plt.show()

# get all the titles as a single string of text
# .str.cat(sep=' ') joins all the titles into one big string
# .fillna('') ensures any missing titles are treated as empty strings
all_titles = df_clean['title'].fillna('').str.cat(sep=' ')

# split the big string into individual words and count them
words = all_titles.split()
word_freq = Counter(words)

# Remove common but uninteresting words (stop words)
common_words = ['the', 'a', 'of', 'in', 'and', 'to', 'for', 'on', 'with', 'by', 'an', 'from', 'at', 'using', 'during', 'COVID-19', 'SARS-CoV-2']
for word in common_words:
    if word in word_freq:
        del word_freq[word]

# Get the 20 most common words
most_common_words = word_freq.most_common(20)
print("20 Most common words in titles (excluding boring words):")
for word, count in most_common_words:
    print(f"{word}: {count}")

# Let's make a bar chart for these too
words, counts = zip(*most_common_words) # This "unzips" the list of tuples
plt.figure(figsize=(12, 8))
plt.barh(words, counts)
plt.title('Most Frequent Words in Paper Titles')
plt.xlabel('Frequency')
plt.tight_layout()
plt.savefig('media/common_words.png')
plt.show()

# A word cloud makes a pretty picture where word size is based on frequency
# Generate the word cloud object
wordcloud = WordCloud(width=800, height=400, background_color='white').generate(all_titles)

# Plot the word cloud
plt.figure(figsize=(12, 8))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off') # Hides the axes
plt.title('Word Cloud of Paper Titles')
plt.tight_layout()
plt.savefig('media/wordcloud.png')
plt.show()

# Save the cleaned dataframe to a CSV for the Streamlit app to use
df_clean.to_csv('cleaned_data.csv', index=False)
print("Cleaned data saved for Streamlit app!")