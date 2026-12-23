# Rebuild from the archived BRH exports

This analysis reads existing data. It does not invoke a PIC solver. Use a new working directory with Python 3.12, NumPy 2, SciPy, pandas, Matplotlib, XlsxWriter, openpyxl, fontTools and lxml. Place the files in this directory together. The font script fetches the Noto Sans KR variable font from Google Fonts if it is absent. Its OFL text is included here.

The two input folders are the exported runs linked in the main analysis, at the exact commits listed in `../analysis.json`. They must contain the per-gap core ZIP, all matched BRH data volumes, metadata and the collisionfree_review summary. Use a clean cache for a different source snapshot. Only unpickle locally generated intermediate data.

```sh
python extract.py "$LEGACY_EXPORT" "$FINE_EXPORT"
python analyse.py
python work.py
python tables.py
python fonts.py
python figures.py
python viewer.py
python audit.py
```

The resulting `publish` and `CSV` folders contain the numerical workbooks, figures, viewer and CSV tables. The audit checks the 15-gap snapshot. UID 191823 in the second 15 mm example is a manually selected comparison trajectory. Image metadata, fonts, workbook timestamps and compression may differ across platforms. This is a post-processing snapshot of existing measurements. No scan status is updated here.
