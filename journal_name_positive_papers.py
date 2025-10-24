import json
import sys
import matplotlib.pyplot as plt
from collections import Counter

def journal_name_counts_positive_papers(json_filename, positive_papers_filename):
    """
    This script counts positive papers from each journal and graphs
    the 20 journals with the most positive papers as a bar chart.

    Input:  A jsonl file containing metadata for academic papers, and 
            txt file listing pubmed IDs for all "positive" papers.

    Output: journal_name_positive_papers.tsv, a tsv file with 
            the number of positive papers each journal has published.
    
            positive_papers_per_journal.png, a bar chart plotting
            the 20 journals with the most positive papers.
    """

    journal_name_positive_papers_counter = Counter()
    total_positive_papers = 0

    #read positive papers list
    with open(positive_papers_filename, "r") as file:
        positive_papers = set(line.strip() for line in file)

    with open(json_filename, "r") as file:
        for line in file:
            record = json.loads(line)
            journal_name = record.get("journal")

            # Count for positive papers only
            if record.get("pmid") in positive_papers:
                journal_name_positive_papers_counter[journal_name] += 1
                total_positive_papers += 1
    
    #bar chart for only "positive" papers
    plt.figure(figsize=(8, 5))
    journals, counts = zip(*journal_name_positive_papers_counter.most_common(20))
    journals = [j if len(j) <= 40 else j[:37] + "..." for j in journals]
    plt.bar(journals, counts, color='skyblue', edgecolor='black')
    plt.xlabel("Publication Name")
    plt.ylabel("Count")
    plt.title("Number of Positive Papers per Journal")
    plt.xticks(rotation=45, ha='right')

    # Add percentage labels (relative to number of positive papers)
    for i, (t, c) in enumerate(zip(journals, counts)):
        percent = (c / total_positive_papers) * 100 if total_positive_papers else 0
        label = f"{percent:.1f}%" if percent >= 0.05 else str(c)
        plt.text(i, c + (0.005 * max(counts)), label, ha='center', va='bottom', fontsize=8)
    
    plt.ylim(0, max(counts) * 1.10)
    plt.tight_layout()
    plt.savefig("positive_papers_per_journal.png")

    #print outputs
    print("\nMost common journals: ")
    for journal, count in journal_name_positive_papers_counter.most_common(8):
        print(f"{journal}: {count} papers")

    #save results to a tsv file
    single_output = "journal_name_positive_papers.tsv"
    all_journals = set(journal_name_positive_papers_counter.keys())
    with open(single_output, "w", encoding="utf-8") as out:
        out.write("Journal\tPositive_Papers\n")
        for journal in sorted(all_journals):
            pos_count = journal_name_positive_papers_counter.get(journal, 0)
            out.write(f"{journal}\t{pos_count}\n")
    print(f"\nSaved single-type counts to '{single_output}'")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python journal_name_positive_papers.py <file_path.jsonl> <file_path.txt>")
        sys.exit(1)
    json_filename = sys.argv[1]
    positive_papers_filename = sys.argv[2]
    journal_name_counts_positive_papers(json_filename, positive_papers_filename)