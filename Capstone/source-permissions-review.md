# Source, timing and permissions review

Reviewed 2026-12-09 against the current workspace and public course/source pages. This is a documentation review, not legal clearance or an exhaustive secrets audit.

The destination `Capstone-Project` repository is now private. The course checklist allows a private repository if the instructional team can access it. This limits public redistribution but does not by itself grant data-use rights; do not make the repository public until the price-data terms are resolved.

| Material | What the record supports | Status / action |
|---|---|---|
| Adobe Q3 FY2026 release and 10-Q | The release supports FY2026 revenue guidance of $26.576–$26.626bn and a ~22.5% GAAP tax assumption. Its ~45% operating-margin target is non-GAAP; it does not support 35% as GAAP margin guidance. The 10-Q reports $4,359m cash and equivalents, $1,280m short-term investments, $1,597m current debt, $4,766m long-term debt, and 389.2m shares as of Sep. 18, 2026. | Correctly treated as an unverified 35% GAAP margin assumption in current capstone validation. These balance-sheet/share figures tie to the cited filing; recheck all other model inputs and as-of dates before investment use. |
| SEC filings | SEC says EDGAR public-filing content is generally free to access and reuse. | Primary filing links are appropriate. Check for any embedded third-party content before republishing excerpts or images. |
| Yahoo Finance ETF prices | `Project 2/prices.csv` records adjusted closes for Oct. 2021–Sep. 2026, downloaded Oct. 22, 2026. The working notes cite Yahoo chart data. Yahoo's terms limit reuse and commercial use; the specific terms applicable to redistributing this historical dataset in a public repository have not been cleared. | Do not mark public redistribution as cleared. Check current terms/provider permissions, or replace the data with a source whose redistribution terms permit the intended repository use. Verify adjustment basis and the final observation's availability date. |
| FRED/ALFRED BAA | Project 2 notes identify the BAA series as Moody's data and record a 30-Sep-2026 vintage ending in Aug. 2026; September's 6.47 observation was available later. The integrated capstone calculation does not use BAA. FRED says third-party series may have separate rights and directs users to the owner for permission before non-personal use. | Do not redistribute the series or imply licensing is cleared. Confirm the series notes and Moody's permission if the broader Project 2 material is published. |
| Private information / credentials | The files reviewed for this note do not require credentials to run. | A full repository-wide privacy and secrets review remains outstanding before publication; do not include private course receipts or credentials. |

## Source links checked

- [Adobe Q3 FY2026 release (SEC)](https://www.sec.gov/Archives/edgar/data/796343/000079634326000147/adbeex991q326.htm)
- [Adobe Q3 FY2026 10-Q (SEC)](https://www.sec.gov/Archives/edgar/data/796343/000079634326000156/adbe-20260828.htm)
- [SEC reuse FAQ](https://www.sec.gov/about/webmaster-frequently-asked-questions)
- [Yahoo Terms of Service](https://legal.yahoo.com/us/en/yahoo/terms/otos/index.html)
- [FRED API terms](https://fred.stlouisfed.org/docs/api/terms_of_use.html)
- [FRED guidance on citing/reusing series](https://fred.stlouisfed.org/help/maps/share-my-fred-map/cite-the-data/)
- [FIN 43900 course repository](https://github.com/CinderZhang/FIN43900-Fall2026)
