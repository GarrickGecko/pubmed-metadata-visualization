import json
import sys
import matplotlib.pyplot as plt
from collections import Counter
from itertools import combinations

def pub_type_counts(json_filename, positive_papers_filename):
    """
    This script creates two bar charts, one showing counts of publication types
    across all papers, while the other shows counts of publication types for only
    "positive" papers (papers used to generate GO annotations). Additionally, a .tsv
    file containing the publication type counts for both all and positive papers is
    also created.

    Input:  A jsonl file containing metadata for academic papers, and txt file listing
            pubmed IDs for all "positive" papers.
    Output: Bar chart of publication type counts for all papers: "pub_types.png"
            Bar chart of publication type counts for positive papers: 
            "positive_paper_pub_types.png"
            "publication_type_counts.tsv" containing publication type counts for both 
            all and positive papers.

    """

    type_counter = Counter()
    positive_papers_type_counter = Counter()
    co_occurrence_counter = Counter()
    positive_papers_co_occurrence_counter = Counter()

    total_papers = 0
    total_positive_papers = 0


    #read positive papers list
    with open(positive_papers_filename, "r") as file:
        positive_papers = set(line.strip() for line in file)


    with open(json_filename, "r") as file:
        for line in file:
            record = json.loads(line)
            pub_types = [pt for pt in record.get("publication_types", []) if "Research Support" not in pt]

            # Count for all papers
            for pub_type in pub_types:
                type_counter[pub_type] += 1
            for type1, type2 in combinations(sorted(set(pub_types)), 2):
                co_occurrence_counter[(type1, type2)] += 1
            total_papers += 1


            # Count for positive papers only
            if record.get("pmid") in positive_papers:
                for pub_type in pub_types:
                    positive_papers_type_counter[pub_type] += 1
                for type1, type2 in combinations(sorted(set(pub_types)), 2):
                    positive_papers_co_occurrence_counter[(type1, type2)] += 1
                total_positive_papers += 1



    #bar chart of number of every type of publication
    plt.figure(figsize=(8, 5))
    types, counts = zip(*type_counter.most_common(20))
    plt.bar(types, counts, color='skyblue', edgecolor='black')
    plt.xlabel("Publication Type")
    plt.ylabel("Count")
    plt.title("Counts of Each Publication Type")
    plt.xticks(rotation=45, ha='right')

    # Add percentage labels (relative to number of papers)
    for i, (t, c) in enumerate(zip(types, counts)):
        percent = (c / total_papers) * 100
        plt.text(i, c + (0.01 * max(counts)), f"{percent:.1f}%", ha='center', va='bottom', fontsize=8)

    plt.ylim(0, max(counts) * 1.10)
    plt.tight_layout()
    plt.savefig("pub_types.png")


    #bar chart for only "positive" papers
    plt.figure(figsize=(8, 5))
    types, counts = zip(*positive_papers_type_counter.most_common(20))
    plt.bar(types, counts, color='skyblue', edgecolor='black')
    plt.xlabel("Publication Type")
    plt.ylabel("Count")
    plt.title("Counts of Each Publication Type (Positive Papers Only)")
    plt.xticks(rotation=45, ha='right')

    # Add percentage labels (relative to number of positive papers)
    for i, (t, c) in enumerate(zip(types, counts)):
        percent = (c / total_positive_papers) * 100 if total_positive_papers else 0
        label = f"{percent:.1f}%" if percent >= 0.05 else str(c)
        plt.text(i, c + (0.005 * max(counts)), label, ha='center', va='bottom', fontsize=8)
    
    plt.ylim(0, max(counts) * 1.10)
    plt.tight_layout()
    plt.savefig("positive_paper_pub_types.png")

    #print outputs
    print("\nMost common publication types: ")
    for type, count in type_counter.most_common(8):
        print(f"{type}: {count} papers")

    print("\nMost common publication type pairings:")
    for (type1, type2), count in co_occurrence_counter.most_common(8):
        print(f"{type1} & {type2}: {count} papers")

    print("\nMost common publication types for posiitive papers:")
    for type, count in positive_papers_type_counter.most_common(8):
        print(f"{type}: {count} papers")

    print("\nMost common publication type pairings for positive papers:")
    for (type1, type2), count in positive_papers_co_occurrence_counter.most_common(8):
        print(f"{type1} & {type2}: {count} papers")

    #save results to a tsv file
    single_output = "publication_type_counts.tsv"
    all_types = set(type_counter.keys())
    with open(single_output, "w", encoding="utf-8") as out:
        out.write("Type\tAll_Papers\tPositive_Papers\n")
        for type in sorted(all_types):
            all_count = type_counter.get(type, 0)
            pos_count = positive_papers_type_counter.get(type, 0)
            out.write(f"{type}\t{all_count}\t{pos_count}\n")
    print(f"\nSaved single-type counts to '{single_output}'")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python pub_type_counts.py <file_path.jsonl> <file_path.txt>")
        sys.exit(1)
    json_filename = sys.argv[1]
    positive_papers_filename = sys.argv[2]
    pub_type_counts(json_filename, positive_papers_filename)