import json
import sys
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from collections import Counter
from adjustText import adjust_text

def mesh_terms_counter(json_filename, positive_papers_filename):
    """
    This script counts mesh terms and determines which ones are
    useful for classifying positive papers by calculating odds ratios
    for each term. 

    Input:  A jsonl file listing MeSH terms for academic papers, and
            txt file containing a list of pubmed IDs for "positive"
            papers (papers which have contributed to GO annotations).

    Output: mesh_terms_scatterplot.png, which contains a scatterplot
            showing log2 odds ratio vs. the number of positive papers 
            for each MeSH term.
            
            mesh_term_counts.tsv, which lists the number of
            papers with each term and the number of positive papers 
            with each term. Additionally, odds ratio and log2 odds
            ratio are also calculated
            
            mesh_term_counts_top_terms.tsv, which contains the same 
            columns as mesh_term_counts.tsv, but only with MeSH terms 
            with >1,000 positive papers or >100,000 papers
    """

    papers_with_mesh_terms_counter = 0
    positive_papers_with_mesh_terms_counter = 0

    total_papers = 0
    total_positive_papers = 0

    count_all_papers = Counter()
    count_positive_papers = Counter()


    #read positive papers list
    with open(positive_papers_filename, "r") as file:
        positive_papers = set(line.strip() for line in file)

    #read mesh terms per paper list
    with open(json_filename, "r") as file:
        for line in file:

            record = json.loads(line)
            pmid = record.get("pmid", "")
            mesh_terms = record.get("mesh_terms", "")

            #count for all papers
            total_papers +=1
            if mesh_terms:
                papers_with_mesh_terms_counter += 1
                for mesh_term in mesh_terms:
                    count_all_papers[mesh_term] += 1
                
            # Count for positive papers only
            if pmid in positive_papers:                    
                total_positive_papers += 1
                if mesh_terms:
                    positive_papers_with_mesh_terms_counter += 1
                    for mesh_term in mesh_terms:
                        count_positive_papers[mesh_term] += 1

    #calculate percentage of papers w/ mesh terms                
    mesh_terms_percentage = papers_with_mesh_terms_counter / total_papers
    positive_papers_mesh_terms_percentage = positive_papers_with_mesh_terms_counter / total_positive_papers

    #convert counters to pandas dataframe
    df_all = pd.DataFrame(count_all_papers.items(), columns=["MeSH_Term", "All_Papers"])
    df_pos = pd.DataFrame(count_positive_papers.items(), columns=["MeSH_Term", "Positive_Papers"])    
    df = pd.merge(df_all, df_pos, on="MeSH_Term", how="outer").fillna(0) # Merge on MeSH term

    #calculate Odds Ratio
    a = df["Positive_Papers"]
    b = df["All_Papers"] - a
    c = total_positive_papers - a
    d = (total_papers - df["All_Papers"]) - c 
    df["Odds_Ratio"] = (a / b)  / (c / d)
    df["log2_OR"] = np.log2(df["Odds_Ratio"])
    df = df.sort_values(by="Odds_Ratio", ascending=False)

    #new df for only terms with many papers
    filtered_df = df[(df["All_Papers"] >= 100000) | (df["Positive_Papers"] >= 1000)]

    # Scatterplot: log2(OR) vs Positive_Papers count
    plt.figure(figsize=(8, 6))
    plt.scatter(filtered_df["log2_OR"], filtered_df["Positive_Papers"], alpha=0.6, edgecolor="black")
    plt.xlabel("log2(Odds Ratio)")
    plt.ylabel("Count in Positive Papers")
    plt.title("MeSH Term Frequency: log2 Odds Ratio vs Positive Paper Count")

    #texts = []
    #subset = filtered_df[filtered_df["Positive_Papers"] > 10000]
    #for _, row in subset.iterrows():
    #    texts.append(plt.text(row["log2_OR"], row["Positive_Papers"], row["MeSH_Term"], fontsize=8))
    #adjust_text(texts, x=subset["log2_OR"].values, y=subset["Positive_Papers"].values, expand_points=10, force_points=10)

    plt.tight_layout()
    plt.savefig("mesh_terms_scatterplot.png", dpi=300)  
    plt.close()

    print("\nSaved scatterplot as 'mesh_terms_scatterplot.png'")

    #save to TSV
    output_file = "mesh_term_counts.tsv"
    df.to_csv(output_file, sep="\t", index=False)
    print(f"\nSaved MeSH term counts to '{output_file}'")

    output_file = "mesh_term_counts_top_terms.tsv"
    filtered_df.to_csv(output_file, sep="\t", index=False)
    print(f"\nSaved top MeSH term counts to '{output_file}'")

    #print text output
    print("\nNumber of papers with MeSH terms: " + str(papers_with_mesh_terms_counter))
    print("Percentage of papers with MeSH terms: " + str(mesh_terms_percentage))
    print("Number of positive papers with MeSH terms: " + str(positive_papers_with_mesh_terms_counter))
    print("Percentage of positive papers with MeSH terms: " + str(positive_papers_mesh_terms_percentage))



if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python mesh_terms_counter.py <file_path.jsonl> <file_path.txt>")
        sys.exit(1)
    json_filename = sys.argv[1]
    positive_papers_filename = sys.argv[2]
    mesh_terms_counter(json_filename, positive_papers_filename)