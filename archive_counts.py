"""Print counts for the historical text files without running analyses."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent
print("file\tmeasure\tcount")


def emit(path, measure, n):
    print(path.relative_to(root), measure, n, sep="\t")


for name in ["xanthomonas_assm_accs.txt", "genomes.txt"]:
    path = root / name
    ids = re.findall(r"^(GC[AF]_\d+\.\d+)", path.read_text(), re.M)
    emit(path, "accession_rows", len(ids))
    emit(path, "distinct_accessions", len(set(ids)))

for path in sorted((root / "ANI").glob("*list*.txt")):
    emit(path, "nonblank_paths", sum(bool(s.strip()) for s in path.read_text().splitlines()))

trees = [root / "phaME_output/test_all.fasttree"]
trees.extend(sorted((root / "iTOL_output").glob("*newick*.txt")))
for path in trees:
    tree = path.read_text().strip()
    # These specific exports have unquoted, comma-free labels with branch lengths.
    tips = re.findall(r"[(,]([^(),:]+):", tree)
    if len(tips) != tree.count(",") + 1 or not tree.endswith(";"):
        raise ValueError(f"Review Newick format in {path}")
    emit(path, "terminal_labels", len(tips))
