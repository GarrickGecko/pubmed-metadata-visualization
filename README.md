# Pubmed Metadata Visualization

Five scripts are included inside this repository: `pub_type_counts.py`, `papers_per_year.py`, `journal_name_positive_papers.py`, `mesh_terms.py`, and `journal_name_positive_papers.py`

### Publication Type Counts
This script creates two bar charts, one showing counts of publication types
across all papers, while the other shows counts of publication types for only
"positive" papers (papers used to generate GO annotations). Additionally, a `.tsv`
file containing the publication type counts for both all and positive papers is
also created.

**Input:**  A `.jsonl` file containing metadata for academic papers, and `.txt` file listing
        pubmed IDs for all "positive" papers.  
**Output:** Bar chart of publication type counts for all papers: `pub_types.png`  
Bar chart of publication type counts for positive papers: 
`positive_paper_pub_types.png`  
`publication_type_counts.tsv` containing publication type counts for both 
all and positive papers.  
**Usage:** `python pub_type_counts.py <file_path.jsonl> <file_path.txt>`


### Papers Per Year
This script creates a histogram showing number of publications per
year using academic publication metadata in `.jsonl` format

**Input:**  A `.jsonl` file containing metadata for academic papers.  
**Output:** `papers_per_year.png`, which contains a histogram showing
    publications per year.    
**Usage:** `python papers_per_year.py <file_path.jsonl>`


### Journal Names Positive Papers
This script counts positive papers from each journal and graphs
the 20 journals with the most positive papers as a bar chart.

**Input:** A `.jsonl` file containing metadata for academic papers, and 
            `.txt` file listing pubmed IDs for all "positive" papers.  
**Output:** `journal_name_positive_papers.tsv`, a tsv file with 
the number of positive papers each journal has published.  
`positive_papers_per_journal.png`, a bar chart plotting
the 20 journals with the most positive papers.  
**Usage:** `python journal_name_positive_papers.py <file_path.jsonl> <file_path.txt>`


### Mesh Terms
This script counts mesh terms and determines which ones are
useful for classifying positive papers by calculating odds ratios
for each term. 

**Input:**  A `.jsonl` file listing MeSH terms for academic papers, and
`.txt` file containing a list of pubmed IDs for "positive"
papers (papers which have contributed to GO annotations).  
**Output:**  `mesh_terms_scatterplot.png`, which contains a scatterplot
showing log2 odds ratio vs. the number of positive papers 
for each MeSH term.  
`mesh_term_counts.tsv`, which lists the number of
papers with each term and the number of positive papers 
with each term. Additionally, odds ratio and log2 odds
ratio are also calculated  
`mesh_term_counts_top_terms.tsv`, which contains the same 
columns as `mesh_term_counts.tsv`, but only with MeSH terms 
with >1,000 positive papers or >100,000 papers  
**Usage:** `python mesh_terms.py <file_path.jsonl> <file_path.txt>`


### Year Published by MeSH Term
This script creates a histogram showing number of publications per
year for a specific GO term, using academic publication metadata in 
`.jsonl` format, as well as mesh term metadata in `.jsonl` format. The
MeSH term is also entered as a parameter.

**Input:** A jsonl file containing metadata for academic papers.  
A jsonl file containing the MeSH terms associated with
academic papers.   
The MeSH term of interest, as a string.  
**Output:**  `term_papers_per_year.png`, which contains a histogram 
            showing publications per year for the MeSH term of interest.   
**Usage:** `python journal_name_positive_papers.py <file_path.jsonl> <file_path.jsonl> <"Mesh Term">`

---

Authored by Garrick Hohm