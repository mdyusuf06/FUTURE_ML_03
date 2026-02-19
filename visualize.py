import matplotlib.pyplot as plt

def plot_top_candidates(df):
    top = df.head(10)

    plt.figure(figsize=(8,5))
    plt.barh(range(len(top)), top["score"])
    plt.yticks(range(len(top)), ["Candidate "+str(i+1) for i in range(len(top))])
    plt.xlabel("Match Score")
    plt.title("Top Candidate Ranking")
    plt.show()
