# Alvorada case registry

The Cases menu links to cases.html. Each published record has a stable AC number and a corresponding HTML page. Edit cases/AC-xxxx.md. Keep unpublished work outside this public repository.

## Editorial conventions

Use the six main sections in order. Keep factual reporting separate from interpretation. Attribute allegations, preserve source dates, number references in order and cite them with [1] or [1, 2]. Record what each source establishes and where the evidence ends. A review without a material change updates last_reviewed only. Update last_revised, version, evidence_through and the revision history for substantive changes. Record only the date precision established by sources.

taxonomy.yaml controls the categories. Choose one primary type. Topics describe subject matter without implying a finding. Evidence labels describe the sources. Monitoring and Developing identify cases for further review. Status refers to the recorded episode. List related cases on one side only. Public IDs are independent of book and working register numbers.

## Build

Run python3 build.py --preview with Python 3.11+, PyYAML and Pandoc 3. Preview locally using Alvorada_Registry_Preview.html. Keep the standalone preview out of the published files. Verify the index, links and source notes. The output in docs includes the case pages, registry and sitemap. Never replace the rest of docs with a subset. Preserve the custom domain and other pages.
