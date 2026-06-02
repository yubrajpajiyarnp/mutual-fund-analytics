# Data Quality Summary

## Dataset: fund_master.csv

Total Records: 37,627

### Findings

- No missing scheme codes.
- No missing scheme names.
- Missing values found:
  - isinGrowth: 29,222
  - isinDivReinvestment: 33,504

These missing values are expected because many historical schemes do not have ISIN information.

## Dataset: nav_history.csv

Total Records: 71,334

Downloaded NAV history for 20 schemes.

### Findings

- NAV records successfully fetched from MFAPI.
- Date and NAV fields populated.
- No ingestion failures observed.

## AMFI Validation

- Total schemes in master: 37,627
- Schemes downloaded: 20
- All downloaded scheme codes exist in fund_master.

## Conclusion

Data ingestion pipeline successfully established.
Fund master and NAV history datasets created successfully.