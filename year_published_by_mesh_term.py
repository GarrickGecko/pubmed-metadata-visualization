import json
import sys
import matplotlib.pyplot as plt


def year_published_by_mesh_term(json_filename_years, json_filename_mesh_terms, term):
    """
    This script creates a histogram showing number of publications per
    year for a specific GO term, using academic publication metadata in 
    .jsonl format, as well as mesh term metadata in .jsonl format. The
    MeSH term is also entered as a parameter.

    Input:  A jsonl file containing metadata for academic papers.
            A jsonl file containing the MeSH terms associated with
            academic papers. 
            the MeSH term of interest, as a string.
    Output: term_papers_per_year.png, which contains a histogram 
            showing publications per year for the MeSH term of interest. 
    """

    years = []
    pmids = []

    # first get pmids that have two-hybrid mesh term
    with open(json_filename_mesh_terms, "r") as file:
        for line in file:
            record = json.loads(line)
            mesh_terms = record.get("mesh_terms", "")
            pmid = record.get("pmid", "")

            if mesh_terms:
                for mesh_term in mesh_terms:
                    if mesh_term == term:
                        pmids.append(pmid)


    # get years of pmids with two hybrid mesh term
    with open(json_filename_years, "r") as file:
        for line in file:
            record = json.loads(line)
            year = record.get("year", "")
            pmid = record.get("pmid", "")

            if pmid in pmids:
                years.append(int(year))

    #histogram of number of papers by year published
    plt.hist(years, bins=range(min(years), max(years) + 1), edgecolor='black')
    plt.xlabel("Publication Year")
    plt.ylabel("Count")
    plt.title("Publications per Year")
    plt.tight_layout()
    plt.savefig(term + "_papers_per_year.png")


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python year_published_by_mesh_term.py <file_path.jsonl> <file_path.jsonl> <MeSH term>")
        sys.exit(1)
    json_filename_years = sys.argv[1]
    json_filename_mesh_terms = sys.argv[2]
    term = sys.argv[3] # "Two-Hybrid System Techniques" for our test
    year_published_by_mesh_term(json_filename_years, json_filename_mesh_terms, term)