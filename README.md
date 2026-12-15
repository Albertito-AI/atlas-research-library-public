# Atlas Research Library: Curation and Preservation Methods

Version 1.0.0 · 13 November 2026

Albert Tan Sin Hon · ORCID [0009-0001-8996-7933](https://orcid.org/0009-0001-8996-7933)

Public edition repository: [atlas-research-library-public](https://github.com/Albertito-AI/atlas-research-library-public).

This public methods edition explains how the Atlas Research Library describes, checks and preserves research resources. It contains a practical guide, a catalogue schema, the existing offline validator and its regression tests, three link-only public references, and a fictional worked example. It is a selected publication package from the owner-managed research library. The source repository and its research collection remain private.

The contribution of this edition is a documented curation workflow with executable checks for metadata and byte integrity. It reports no new mathematical result and makes no claim of independent peer review, demonstrated learning effectiveness or automated legal clearance.

## Read and reproduce

1. Read [Curation and preservation methods](docs/METHODS.md).
2. Follow the [worked example](examples/README.md) to distinguish a source reference, a local byte check and a substantive review.
3. Inspect the [public reference catalogue](data/catalogue.json) and [catalogue schema](schemas/catalogue.schema.json).
4. Run the checks below with Python 3.10 or later. Only the Python standard library is required. The checks make no network calls.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate_library.py
python3 scripts/validate_library.py --catalogue examples/catalogue.json
python3 scripts/verify_manifest.py
```

The default catalogue holds three external public source references. `reference` means the validator has not acquired or verified their remote contents. The fictional local example is checked against its measured checksum. The test suite exercises changed bytes, unsafe paths, symlinks, duplicate records, credential-bearing URLs, missing provenance and overstated verification labels.

When editing a listed file, review the change before updating its entry in `PROVENANCE.json`. For example, `wc -c < README.md` gives the revised byte count for `size`, and `sha256sum README.md` gives the digest for `sha256`. Run `python3 scripts/verify_manifest.py` before submitting the change.

## Publication scope

The edition adapts the original library's formats, provenance and curation guidance for public use. Existing validation code and tests retain their MIT licence. The schema and three reference records are selected from the source repository. The provenance manifest identifies the exact source revision and the derivation of included files.

Excluded material includes the private catalogue, mirrored research collections, access administration, membership drafts, private School records and confidential editorial material. No Git history is included. The linked public projects remain separate works under their own rights; their research results are not republished here as new findings.

Read [RIGHTS.md](RIGHTS.md) before reuse. Original prose and catalogue material retain reserved rights. Public readability does not create a blanket open-content licence. The code licence applies only within its stated scope.

## Related software example

[Colibri Atlas: Evidence Replay 0.1.0a1](https://github.com/Albertito-AI/colibri-atlas/tree/main/examples/atlas_evidence) is a separate public
prototype that retains a local candidate response and its supplied source
snapshots, checks quotation spans, optionally rechecks policy through Atlas
Reweave and exports a RegNav Source Watch manifest with `context` relations.
It is linked for inspection; its code and generated captures are not included in
this methods edition or its three-record reference catalogue.

Archived related software release: [Evidence Replay 0.1.0a1 (public prototype)](https://doi.org/10.5281/zenodo.24206408).

The [validation record](https://github.com/Albertito-AI/colibri-atlas/blob/main/examples/atlas_evidence/VALIDATION.md) reports **48 tests passed, zero skips**,
including Colibri's actual HTTP gateway with a scripted engine double.
Real-model quality remains untested. Literal agreement and hash consistency do
not establish semantic support, source authenticity or scholarly quality.

## Citation and limitations

The version DOI identifies the public methods edition released on 13 November 2026. If your work uses subsequent changes to the catalogue or code, give the Git commit as well. [Archived edition 1.0.0](https://doi.org/10.5281/zenodo.24195063) · [Citation metadata](CITATION.cff).

Validation establishes conformity with the implemented checks. It does not prove the truth of a research claim, authenticate an author, assess scholarly quality, confirm a reader's access, or determine whether copying is legally permitted. [VALIDATION.md](VALIDATION.md) records the checks performed for this edition. Preservation here means retaining identifiable files and their provenance; long-term institutional preservation depends on the repository where the release is deposited.

## ESG law and governance research exercise

A researcher finds a reference to stakeholder engagement in paragraph 3.6 of a Singapore reporting guide. A later reader finds the passage in paragraph 3.5. Is the original citation wrong?

Start with the [Singapore and Thailand disclosure dataset](https://github.com/Albertito-AI/sg-th-disclosure-data). In the evidence table, follow `sg-stakeholders-2023` and `sg-stakeholders-2025` to their respective source versions. Describe each version separately. Record the reporting year, paragraph, publisher and the precise words that support the observation. Preserve the first pinpoint even if the later guide renumbers the passage.

Repeat the exercise with `th-stakeholders-2025`. Distinguish the clause in the Thai form from the source that establishes when the successor form applies. Mark your translation and record who checked it. Leave uninspected links at reference level.

[Albert Tan Sin Hon’s research guide](https://alberttansinhon.com/asean-esg-law/) connects these sources to questions about board responsibility and enforcement.

## Sport governance teaching application

Use the public evidence schema to catalogue a tribunal decision, a regulator’s order and a sponsor statement with dates and distinct evidentiary weight. [Exercise and records](https://github.com/Albertito-AI/sport-governance-and-administration/blob/main/cases/README.md) · [Albert Tan’s book and teaching companion](https://alberttansinhon.com/sport-governance/).
