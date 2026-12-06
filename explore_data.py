from persian_sentiment.data import read_split


trainData = read_split("train")
testData = read_split("test")
devData = read_split("dev")

#print(trainData.head())
#print(trainData.shape)
#print(trainData.columns)
#print(trainData.dtypes)

#print(trainData["label"].value_counts(normalize=True) * 100)

#print(trainData.isna())

#print(df.isna())

#print(df.duplicated().sum())

#print(df.duplicated(subset=["comment"]).sum())

# Count unique comments with the same label shared between splits.
columns = ["comment"]
train_comments = trainData[columns].dropna().drop_duplicates()
dev_comments = devData[columns].dropna().drop_duplicates()
test_comments = testData[columns].dropna().drop_duplicates()

train_dev = train_comments.merge(dev_comments, on=columns, how="inner")
train_test = train_comments.merge(test_comments, on=columns, how="inner")
dev_test = dev_comments.merge(test_comments, on=columns, how="inner")
all_three = train_dev.merge(test_comments, on=columns, how="inner")

print("Shared train/dev:", len(train_dev))
print("Shared train/test:", len(train_test))
print("Shared dev/test:", len(dev_test))
print("Shared across all three:", len(all_three))

# Count words separated by whitespace; Persian half-spaces stay within a word.
for split_name, data in {"Train": trainData, "Dev": devData, "Test": testData}.items():
    comments = data["comment"].dropna().reset_index(drop=True)
    print(type(trainData))     # pandas DataFrame
    print(type(comments))      # pandas Series

    print(f"\n{split_name} comment word counts:")

    if comments.empty:
        print("No non-missing comments.")
        continue

    word_counts = comments.str.split().str.len()
    word_counts = comments.str.split().str.len()

    limit = int(word_counts.quantile(0.95, interpolation="higher"))

    print(f"At least 95% of comments have {limit} words or fewer.")

    # If several comments tie, show the first one.
    shortest_index = word_counts.idxmin()
    longest_index = word_counts.idxmax()

    print(f"Shortest ({word_counts.loc[shortest_index]} words):", comments.loc[shortest_index])
    print(f"Longest ({word_counts.loc[longest_index]} words):", comments.loc[longest_index])
    print("Median words per comment:", word_counts.median())
