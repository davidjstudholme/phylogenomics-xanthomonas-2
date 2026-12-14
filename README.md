# The proposed transfer of 20 pathovars to *Xanthomonas euvesicatoria*

The paper evaluates the placement of pathovars historically assigned to *X. campestris*. Figure 1 shows the core-genome phylogeny. Grey circles mark genomes sequenced for the study.

Harrison J, Hussain RMF, Aspin A, Grant MR, Vicente JG & Studholme DJ (2023). [Phylogenomic Analysis Supports the Transfer of 20 Pathovars from *Xanthomonas campestris* into *Xanthomonas euvesicatoria*](https://doi.org/10.3390/taxonomy3010003). *Taxonomy* **3**, 29–45.

## Figure 1 and tree downloads

[Published Figure 1](https://www.mdpi.com/2673-6500/3/1/3) · [Interactive iTOL tree](https://itol.embl.de/tree/31532436257011668934683)

| Tree file | Tips | Use |
| --- | ---: | --- |
| [PhaME FastTree output](phaME_output/test_all.fasttree) | 70 | Analysis output with original labels |
| [iTOL Newick](iTOL_output/newick-formatted_tree.txt) | 70 | Display labels, also available as [NEXUS](iTOL_output/nexus-formatted_tree.txt) and [phyloXML](iTOL_output/phyloxml-formatted_tree.xml) |

Both files have 70 tips. Equal counts alone cannot establish identical topology. Some iTOL labels contain literal square brackets around historical names. Readers that interpret brackets as Newick comments may hide part of a label.

## Methods and supporting data

[Historical study instructions](HISTORICAL_METHODS.md) · [Assembly accessions](xanthomonas_assm_accs.txt) · [Genome labels](genomes.txt) · [Naming script](rename_files.pl) · [CheckM records](checkm/)

The paper identifies PhaME and FastTree for Figure 1. The [FastTree configuration](phame.fasttree.ctl) and [IQ-TREE configuration](phame.iqtree.ctl) are separate files. The download list contains 157 rows and 122 distinct versioned accessions. The naming table contains 69 uncommented accession rows. The reference ATCC 33913 appears in the tree separately from those 69 entries.

The [FastANI query list](ANI/query_list.txt) has 32 paths. Two reference lists and two sets of results survive.

| Reference list | Pairwise results | Matrix header |
| --- | --- | ---: |
| [7 paths](ANI/ref_list.txt) | [Short output](ANI/all-versus-all.fastANI.short.out) | [39](ANI/all-versus-all.fastANI.short.out.matrix) |
| [36 paths](ANI/ref_list.long.txt) | [Longer output](ANI/all-versus-all.fastANI.out) | [68](ANI/all-versus-all.fastANI.out.matrix) |

These associations follow the list sizes and matrix headers. The [command record](ANI/command.txt) names a different output prefix, so the exact file history remains uncertain. The [assembly folder](assembly/) holds three scripts labelled 2057.

### Reading the historical instructions

- The PhaME example copies `phame.fasttree.ctl` but subsequently refers to `phame.ctl`. The archived FastTree configuration is named `phame.fasttree.ctl`.
- The example reference filename ends in `33913_T_PT.fasta`. The ANI reference list uses `33913_T.fasta`. The naming table has no ATCC 33913 row, although the download list contains GCA_000007145.1.

## Archive notes

The [original instructions](HISTORICAL_METHODS.md) preserve the previous README verbatim, including its historical software options and working paths. The ANI lists contain paths relative to the original analysis environment. The archive documents a completed study. The analyses have not been rerun for this guide.

[File counts](archive_counts.tsv) describe individual files. Accession rows, tree tips and ANI paths measure different things. To verify the counts offline from the repository root, use Python 3 and diff. No output indicates agreement.

```bash
python3 archive_counts.py | diff -u archive_counts.tsv -
```

## Related publications and repositories

- [Ten phylogenomically important Xanthomonas strains](https://github.com/davidjstudholme/phylogenomics-xanthomonas-1): companion published phylogenomic study.
- [Serbian X. euvesicatoria genomes](https://github.com/davidjstudholme/xanthomonas-euvesicatoria-serbia): separate comparative genomic study of pepper isolates.
- [NCPPB Xanthomonas genome reassessment](https://github.com/davidjstudholme/ncppb-xanthomonas): separate taxonomic study.

These projects use different analysis sets. Check exact assembly versions before comparing results.

---

[David J. Studholme](https://github.com/davidjstudholme) · [Research catalogue](https://github.com/davidjstudholme/davidjstudholme/blob/main/RESEARCH_CATALOGUE.md)
