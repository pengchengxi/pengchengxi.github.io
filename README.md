# Pengcheng Xi — Academic website

Static academic website for GitHub Pages. Open index.html in a browser.

## Maintenance

Edit the JSON files in data/ (publications, students, projects, activities, news), then run `python tools/build.py` with Python 3 from the repository root. Commit the updated data and generated HTML together. The script also regenerates data/publications.bib. No third-party packages are required.

Use unique publication IDs and set featured: true for homepage selections. Keep supervision appointments separate unless identities and dates are confirmed; update the current-term heading in tools/build.py when a new term starts.

The legacy Google Site remains linked as an archive.
