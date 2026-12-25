import matplotlib.pyplot as plt
import requests


URL = "http://127.0.0.1:8000/scores.json"


def fetch_scores(url):
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.json()


def clean_scores(records):
    if not isinstance(records, list):
        print("Expected a list of records.")
        return []

    cleaned = []

    for record in records:
        if not isinstance(record, dict) or "name" not in record:
            print(f"Skipping malformed record: {record}")
            continue

        score = record.get("score")
        if (
            isinstance(score, (int, float))
            and not isinstance(score, bool)
            and 0 <= score <= 100
        ):
            cleaned.append(record)
        else:
            print(f"Skipping invalid score: {record}")

    return cleaned


def average(records):
    if not records:
        return None

    return sum(record["score"] for record in records) / len(records)


def plot_scores(records, avg):
    names = [record["name"] for record in records]
    scores = [record["score"] for record in records]

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(names, scores, label="Score")

    if avg is not None:
        ax.axhline(avg, color="red", linestyle="--", label=f"Average: {avg:.2f}")

    ax.set_xlabel("Student")
    ax.set_ylabel("Score")
    ax.set_title("Student Scores")
    ax.tick_params(axis="x", rotation=45)
    ax.legend()
    fig.tight_layout()
    fig.savefig("scores.png")
    plt.close(fig)


def main():
    try:
        records = fetch_scores(URL)
    except requests.exceptions.RequestException as error:
        print(f"Could not fetch scores: {error}")
        return

    records = clean_scores(records)
    avg = average(records)

    if not records:
        print("No valid scores to plot.")
        return

    print(f"Valid students: {len(records)}")
    print(f"Average score: {avg:.2f}")
    plot_scores(records, avg)
    print("Saved the chart to scores.png")


if __name__ == "__main__":
    main()
