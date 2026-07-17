import matplotlib.pyplot as plt

def save_bar_chart(df, x, y, title, xlabel, ylabel, filename):
    plt.figure(figsize=(10,5))
    plt.bar(df[x], df[y])

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig(filename)

    plt.close()