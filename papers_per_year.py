import json
import sys
import matplotlib.pyplot as plt

def papers_per_year(json_filename):
    """
    This script creates a histogram showing number of publications per
    year using academic publication metadata in .jsonl format

    Input:  A jsonl file containing metadata for academic papers.
    Output: papers_per_year.png, which contains a histogram showing
            publications per year.
    """
    years = []

    # Extract list of years
    with open(json_filename, "r") as file:
        for line in file:
            record = json.loads(line)
            year = record.get("year", "")
            if int(year) >= 1950:
                years.append(int(year))
                


    #histogram of number of papers by year published
    plt.hist(years, bins=range(min(years), max(years) + 1), edgecolor='black')
    plt.xlabel("Publication Year")
    plt.ylabel("Count")
    plt.title("Publications per Year")
    plt.tight_layout()
    plt.savefig("papers_per_year.png")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python papers_per_year.py <file_path.jsonl>")
        sys.exit(1)
    json_filename = sys.argv[1]
    papers_per_year(json_filename)