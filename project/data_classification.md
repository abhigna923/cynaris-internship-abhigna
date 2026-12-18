# Data Classification Policy

## Dataset: Cleaned Employee Dataset

| Column | Data Classification | Reason | Protection Strategy |
|---|---|---|---|
| Name | Personal Data | Identifies an individual | Mask names in public reports |
| Age | Internal | Personal demographic information | Show age ranges in dashboards |
| Salary | Confidential | Sensitive employment information | Restrict access and display salary ranges |
| City | Internal | General location information | Use aggregated city-level reports |

## PII Identification

- **Name:** Direct personal identifier.
- **Age:** Personal information when linked to an identifiable person.
- **Salary:** Confidential employment information.
- **City:** May become identifying when combined with other information.

## Protection Strategies

1. Mask names in shared reports.
2. Restrict salary data to authorised users.
3. Use aggregated age and salary ranges in dashboards.
4. Apply role-based access control.
5. Avoid sharing identifiable employee records publicly.

## Data Privacy Policy

Employee data must be accessed only for authorised purposes. Personal information should be protected through masking, access restrictions and appropriate data-handling practices.