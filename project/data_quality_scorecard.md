# Data Quality Scorecard
**Project:** Employee Dataset Governance  
**Framework:** DAMA-DMBOK  
**Dataset:** cleaned_dataset.csv  
**Records:** 8  
**Columns:** 4

## 1. Data Quality Assessment

| Quality Dimension | Score | Assessment |
|---|---:|---|
| Completeness | 100% | No missing values |
| Accuracy | 100% | Passed defined range checks |
| Consistency | 100% | Text formatting is standardised |
| Timeliness | N/A | No timestamp column available |
| Uniqueness | 100% | No duplicate records |
| Validity | 100% | Passed defined validation checks |

*Note: Accuracy represents rule-based checks, not independent verification of real-world truth.*

## 2. Great Expectations Validation

- Total expectations: 8
- Clean dataset: 8 passed
- Faulty dataset: 3 failed
- Injected errors detected:
  - Missing Name
  - Age above permitted range
  - Negative Salary

## 3. Data Classification

| Column | Classification |
|---|---|
| Name | Personal Data (PII) |
| Age | Internal |
| Salary | Confidential |
| City | Internal |

## 4. Improvement Recommendations

1. Mask employee names in shared reports.
2. Restrict access to confidential salary information.
3. Add a timestamp column to monitor data freshness.
4. Continue automated validation using Great Expectations.
5. Monitor duplicate records and invalid values regularly.

## 5. Conclusion

The cleaned dataset passed all eight Great Expectations validations. Three intentionally introduced data quality errors were successfully detected. Data classification and a producer-consumer data contract were also prepared to support reliable and responsible data usage.