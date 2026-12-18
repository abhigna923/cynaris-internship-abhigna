
import pandas as pd
import great_expectations as gx
from pathlib import Path
from html import escape

# Load dataset
df = pd.read_csv("project/cleaned_dataset.csv")

# Create Great Expectations context
context = gx.get_context()

# Create Pandas datasource
datasource = context.data_sources.add_pandas(
    name="data_governance_datasource"
)

# Create dataframe asset
asset = datasource.add_dataframe_asset(
    name="cleaned_dataset"
)

# Create batch definition
batch_definition = asset.add_batch_definition_whole_dataframe(
    name="cleaned_dataset_batch"
)

# Create batch
batch = batch_definition.get_batch(
    batch_parameters={"dataframe": df}
)

# Create expectation suite
suite = gx.ExpectationSuite(
    name="data_quality_suite"
)

context.suites.add(suite)

# Create validator
validator = context.get_validator(
    batch=batch,
    expectation_suite=suite
)

# Define 8 expectations
validator.expect_column_values_to_not_be_null(
    column="Name"
)

validator.expect_column_values_to_not_be_null(
    column="Age"
)

validator.expect_column_values_to_be_between(
    column="Age",
    min_value=18,
    max_value=100
)

validator.expect_column_values_to_not_be_null(
    column="Salary"
)

validator.expect_column_values_to_be_between(
    column="Salary",
    min_value=0
)

validator.expect_column_values_to_not_be_null(
    column="City"
)

validator.expect_column_values_to_be_of_type(
    column="Name",
    type_="str"
)

validator.expect_column_values_to_be_of_type(
    column="City",
    type_="str"
)

# Validate dataset
result = validator.validate()

# Print results
print("\nGREAT EXPECTATIONS VALIDATION")
print("-" * 45)

for item in result.results:
    expectation = item.expectation_config.type
    print(expectation, ":", item.success)

print("\nOverall Success:", result.success)

# Generate HTML validation report
rows = ""

for item in result.results:
    expectation = escape(item.expectation_config.type)
    status = "PASSED" if item.success else "FAILED"
    rows += f"<tr><td>{expectation}</td><td>{status}</td></tr>"

html_report = f"""
<html>
<head>
<title>Data Quality Validation Report</title>
<style>
body {{ font-family: Arial; margin: 40px; }}
table {{ border-collapse: collapse; width: 100%; }}
th, td {{ border: 1px solid #ddd; padding: 12px; }}
th {{ background: #eeeeee; }}
</style>
</head>
<body>
<h1>Great Expectations Validation Report</h1>
<p>Dataset: cleaned_dataset.csv</p>
<p>Overall Success: {result.success}</p>
<table>
<tr><th>Expectation</th><th>Status</th></tr>
{rows}
</table>
</body>
</html>
"""

Path("project/gx_validation_report.html").write_text(
    html_report,
    encoding="utf-8"
)

print("\nHTML report saved successfully!")
