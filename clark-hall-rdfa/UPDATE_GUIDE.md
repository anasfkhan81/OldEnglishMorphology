**Updating the Clark Hall XML, RDF and interface**

This guide is for the Windows copy of `anasfkhan81/OldEnglishMorphology` managed with GitHub Desktop. The package was prepared from repository commit `d3c93366d823415abf1092e713782802e69442a2`, checked on 10 December 2026.

The repository already has an extractor: `clark-hall-rdfa/scripts/extract_rdfa.py`. This package replaces its obsolete hard-coded inputs with defaults for the current files, optional input/output arguments, progress messages, and error handling.

The three current data files are:

| File, relative to the repository folder | What it contains |
| --- | --- |
| `clark-hall-rdfa/data/XML/CH_tei.xml` | The merged and corrected TEI dictionary. |
| `clark-hall-rdfa/data/XML/CH_rdfa.xml` | The dictionary with RDFa attributes. This is the extraction input. |
| `clark-hall-rdfa/output/CH_rdf.ttl` | The RDF statements extracted from the RDFa XML, written in Turtle syntax. The interface loads this file. |

The extractor reads the RDFa already present. It does not rerun the TEI-to-RDFa converter, edit XML, invent relationships, or add reverse cellmate statements by inference. Identical RDF triples are stored once in the graph.

**1. Open and synchronise your local repository.**

Open GitHub Desktop and select `anasfkhan81/OldEnglishMorphology`. Select `main`, click **Fetch origin**, and then **Pull origin** if offered.

If the repository is not cloned yet, choose **File > Clone repository > URL**, enter `https://github.com/anasfkhan81/OldEnglishMorphology`, choose a local folder, and click **Clone**. Use the GitHub account Fahad invited and accept his invitation if it is still pending.

Choose **Repository > Show in Explorer** to open the local repository folder. This is the folder containing `demo`, `clark-hall-rdfa` and `shacl`. All commands below run from this folder.

**2. Copy the package into the repository.**

Unzip `Clark_Hall_repo_update.zip` into a temporary folder. Copy its `clark-hall-rdfa`, `demo` and `shacl` folders into your existing repository folder. Allow Windows to merge the folders and replace matching files. Do not delete the existing repository folders first.

The package contains only the supplied replacements and additions:

- `clark-hall-rdfa/scripts/extract_rdfa.py`
- `clark-hall-rdfa/requirements-rdfa.txt`
- `clark-hall-rdfa/output/CH_rdf.ttl`
- `clark-hall-rdfa/UPDATE_GUIDE.md`
- `demo/queries/class-agreement.md`
- `demo/queries/headword-variation.md`
- `clark-hall-rdfa/scripts/query_verbs.py`
- `clark-hall-rdfa/scripts/test_ontology.py`
- `shacl/validate_shacl.py`

The last three files have only path corrections. The two query scripts still query the small lacan example. The SHACL runner still targets the ontology; this change does not turn it into a validator of the complete dictionary. These three scripts do not run during website deployment.

**3. Confirm the XML inputs.**

Your repository already contained `CH_tei.xml` and `CH_rdfa.xml` when this package was prepared. They are not included again. If you have subsequently edited them, copy the latest versions into `clark-hall-rdfa/data/XML/`, keeping those exact filenames.

The included Turtle file was extracted from the uploaded `CH_rdfa.xml` at the commit above. If you change that XML, regenerate the Turtle in step 4 before publishing. Any corrections made directly in your RDFa XML are preserved by extracting from that file.

**4. Generate or regenerate the Turtle file.**

In File Explorer, open the repository folder, click the address bar, type `powershell`, and press Enter.

Install the extraction libraries once:

```powershell
python -m pip install -r .\clark-hall-rdfa\requirements-rdfa.txt
```

Run the extractor:

```powershell
python .\clark-hall-rdfa\scripts\extract_rdfa.py
```

Its defaults read `clark-hall-rdfa/data/XML/CH_rdfa.xml` and write `clark-hall-rdfa/output/CH_rdf.ttl`. Paths are resolved relative to the script's location, so the defaults do not depend on PowerShell's current directory.

The equivalent command with explicit filenames, from the repository folder, is:

```powershell
python .\clark-hall-rdfa\scripts\extract_rdfa.py .\clark-hall-rdfa\data\XML\CH_rdfa.xml .\clark-hall-rdfa\output\CH_rdf.ttl
```

Only one of these extraction commands is needed. The script prints stages for extraction, writing and completion; it does not display a percentage during extraction.

For the uploaded source used here, the result was **274,440 RDF triples**, approximately **15.1 MiB**, including **1,233 explicit cellmate triples**. Extraction took about 40 seconds on the test machine; your runtime may differ. Different source XML can legitimately produce different totals.

The supplied Turtle file is already generated, so this step is optional for this exact source and necessary after future RDFa changes. On a reported error, correct the input/problem before publishing. The script replaces an existing output only after extraction and serialisation succeed.

**5. Confirm the interface paths.**

The supplied versions of both `demo/queries/class-agreement.md` and `demo/queries/headword-variation.md` replace the old dictionary endpoint with:

```text
https://raw.githubusercontent.com/anasfkhan81/OldEnglishMorphology/refs/heads/main/clark-hall-rdfa/output/CH_rdf.ttl
```

No additional manual edit is needed if you copied those files. Their query text and other four source URLs are unchanged. The separate working-model examples remain loaded, as in the existing interface; separating those illustrative graphs from corpus queries is an additional interface decision, not a prerequisite for this upload.

**6. Remove the superseded dictionary exports.**

After the new Turtle file exists, delete these two files from the local repository using File Explorer:

- `clark-hall-rdfa/output/clark_hall_rdfa.ttl` — old manual subset.
- `clark-hall-rdfa/output/clark_hall_rdfa_v1.ttl` — old automatic dictionary export.

GitHub Desktop will show these deletions. Git history retains their previous versions. Keep `output/lacan.ttl` and `output/sample.ttl`, which are examples. The old separate manual RDFa XML was already removed in the checked repository commit.

**7. Keep the other RDF resources for their own purposes.**

Keep `rdf/chm_ontology.ttl`, which defines classes and cellmate; `rdf/oe_bibl.ttl`, which describes sources; and the hand-built modelling/example Turtle files. Do not replace these with the dictionary export.

`rdf/oe_comparison.ttl` comes from `data/strong_verb_comparison.tsv`, not from the RDFa XML. Keep it when that spreadsheet is unchanged. If you edit the spreadsheet, regenerate the comparison RDF from the repository folder with:

```powershell
python .\clark-hall-rdfa\scripts\generate_comparison.py
```

If the comparison data or its queries change, its saved reports can also be regenerated. These commands are only for that separate update:

```powershell
python -m pip install pyoxigraph
python .\clark-hall-rdfa\scripts\query_comparison.py .\clark-hall-rdfa\queries\01_class_agreement.rq | Set-Content -Encoding UTF8 .\clark-hall-rdfa\results\01_class_agreement.txt
python .\clark-hall-rdfa\scripts\query_comparison.py .\clark-hall-rdfa\queries\06_comparison_statistics.rq | Set-Content -Encoding UTF8 .\clark-hall-rdfa\results\06_comparison_statistics.txt
python .\clark-hall-rdfa\scripts\query_comparison.py .\clark-hall-rdfa\queries\07_optional_prefix_statistics.rq | Set-Content -Encoding UTF8 .\clark-hall-rdfa\results\07_optional_prefix_statistics.txt
```

Only keep new reports if each command completes without errors. Comparison generation cannot infer changes to the spreadsheet from changes in the XML: review spreadsheet IDs or class assignments separately if you changed those.

**8. Commit and push the update.**

Return to GitHub Desktop and inspect **Changes**. You should see the new Turtle file, extractor and requirements, the two interface pages, this guide, the three path corrections and the two old Turtle deletions. The XML files appear as changed only if you replaced them again. Do not include unrelated edits.

Use this commit summary:

```text
Update dictionary RDF export and interface data paths
```

Click **Commit to main**, then **Push origin**. If the repository requires a pull request, use a branch and GitHub Desktop's pull-request flow; the main-based website changes after that pull request is merged.

**9. Check deployment and the published files.**

On GitHub, open the repository's **Actions** tab. Find the new **Deploy VitePress site to Pages** run and wait for it to succeed. Its details show any build/deployment error. The workflow rebuilds the interface; it does not run the Python extractor, so the generated Turtle must be included in the commit.

Confirm `output/CH_rdf.ttl` exists online and both interface pages point to it. Open `https://anasfkhan81.github.io/OldEnglishMorphology/` and refresh with Ctrl+F5, then try the existing query pages.

The Class agreement and Headword variation queries use statements from `oe_comparison.ttl`. Their result tables can remain unchanged after updating the dictionary RDF. That is expected if the comparison spreadsheet stayed the same.

**For later dictionary updates:** synchronise the repository, replace the updated XML files, rerun the extractor, and commit/push the changed XML and Turtle together. Keep `CH_rdf.ttl` as the stable output name so the interface paths do not need changing each time.

**What was checked in this package:** the complete uploaded RDFa was extracted successfully, the resulting Turtle was parsed again, representative form links and Old English language tags were inspected, and extraction errors were checked to preserve an existing output. This verifies extraction and the supplied paths; it is not a new linguistic audit of every dictionary entry or a complete SHACL validation.

Relevant sources:

- Repository extractor: https://github.com/anasfkhan81/OldEnglishMorphology/blob/main/clark-hall-rdfa/scripts/extract_rdfa.py
- Interface source lists: https://github.com/anasfkhan81/OldEnglishMorphology/tree/main/demo/queries
- Deployment workflow: https://github.com/anasfkhan81/OldEnglishMorphology/blob/main/.github/workflows/deploy.yml
- GitHub Desktop cloning: https://docs.github.com/en/desktop/adding-and-cloning-repositories/cloning-and-forking-repositories-from-github-desktop
- GitHub Desktop commit and push: https://docs.github.com/en/desktop/making-changes-in-a-branch/committing-and-reviewing-changes-to-your-project-in-github-desktop
