
import pandas as pd
import great_expectations as gx

# Load faulty dataset
df = pd.read_csv("project/faulty_dataset.csv")

# Create Great Expectations context
context = gx.get_context()

datasource = context.data_sources.add_pandas(
    name="faulty_datasource"
)

asset = datasource.add_dataframe_asset(
    name="faulty_dataset"
)

batch_definition = asset.add_batch_definition_whole_dataframe(
    name="faulty_batch"
)

batch = batch_definition.get_batch(
    batch_parameters={"dataframe": df}
)

suite = gx.ExpectationSuite(
    name="faulty_data_quality_suite"
)

context.suites.add(suite)

validator = context.get_validator(
    batch=batch,
    expectation_suite=suite
)

# Three checks designed to catch our injected errors
validator.expect_column_values_to_not_be_null(
    column="Name"
)

validator.expect_column_values_to_be_between(
    column="Age",
    min_value=18,
    max_value=100
)

validator.expect_column_values_to_be_between(
    column="Salary",
    min_value=0
)

# Run validation
result = validator.validate()

print("\nFAULTY DATASET VALIDATION")
print("-" * 40)

for item in result.results:
    print(
        item.expectation_config.type,
        ":",
        item.success
    )

print("\nOverall Success:", result.success)

print("\nFailed Expectations:", result.statistics["unsuccessful_expectations"])
