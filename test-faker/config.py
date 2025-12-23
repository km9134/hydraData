"""Configuration for Faker API."""

# AWS Lambda configuration
LAMBDA_TIMEOUT = 30
LAMBDA_MEMORY = 128

# Faker configuration
DEFAULT_DATA_TYPE = "person"
MAX_ITEMS_PER_REQUEST = 100

# Supported data types
SUPPORTED_DATA_TYPES = ["person", "company", "address", "credit_card"]
