# Test Faker - AWS Lambda API

A serverless API built with Python, Faker, and AWS Lambda that generates fake data in JSON format.

## Features

- Generate fake persons, companies, addresses, and credit cards
- JSON API endpoint for AWS Lambda
- Built with UV for fast Python package management
- Linting and formatting with Ruff
- Type hints for better code quality

## Setup

### Prerequisites

- Python 3.11+
- UV (will be installed automatically)

### Installation

```bash
make init
```

This will install UV and all project dependencies.

## Usage

### How to Use

The API accepts dynamic field parameters using the `fields` query parameter. You can specify any Faker method or provide custom data lists.

#### Field Types

**1. Faker Methods**
Use any Faker library method name (e.g., `name`, `email`, `address`, `company`, `job`, `phone_number`, etc.)

**2. Faker Methods with Parameters**
Call Faker methods with custom parameters using the format: `methodname(param1='value1',param2='value2')`
Examples: `numerify(text='###')`, `numerify(text='AMD Ryzen % %%##X')`, `bothify(letters='???', digits='###')`

**3. Custom Data Lists**
Provide custom data in the format: `fieldname:[value1,value2,value3]`
The API will randomly select one value from the list for each request.

### Local Testing

#### Using the Direct Function
```python
from faker_generator import generate_fake_data

# Generate with Faker methods
result = generate_fake_data("name", "email", "address")
print(result)
# Output: {"name": "John Doe", "email": "john@example.com", "address": "123 Main St"}

# Generate with parameterized Faker methods
result = generate_fake_data("numerify(text='###')")
print(result)
# Output: {"numerify": "847"}

result = generate_fake_data("numerify(text='AMD Ryzen % %%##X')")
print(result)
# Output: {"numerify": "AMD Ryzen 9 5563x"}

# Generate with custom data
result = generate_fake_data("department:[engineering,sales,marketing]")
print(result)
# Output: {"department": "engineering"}

# Mix all types together
result = generate_fake_data("name", "numerify(text='###')", "role:[admin,user,guest]")
print(result)
# Output: {"name": "John Doe", "numerify": "592", "role": "admin"}
```

#### Using the Lambda Handler
```python
from handler import lambda_handler
import json

# Test with Faker methods
event = {
    "queryStringParameters": {
        "fields": "name,email,phone_number",
        "count": "2"
    }
}
result = lambda_handler(event, None)
body = json.loads(result["body"])
print(body)

# Test with parameterized Faker methods
event = {
    "queryStringParameters": {
        "fields": "name,numerify(text='###')",
        "count": "1"
    }
}
result = lambda_handler(event, None)
body = json.loads(result["body"])
print(body)

# Test with custom data
event = {
    "queryStringParameters": {
        "fields": "name,status:[active,inactive,pending]",
        "count": "3"
    }
}
result = lambda_handler(event, None)
body = json.loads(result["body"])
print(body)

# Test with all types mixed
event = {
    "queryStringParameters": {
        "fields": "name,numerify(text='AMD Ryzen % %%##X'),department:[engineering,sales,marketing]",
        "count": "2"
    }
}
result = lambda_handler(event, None)
body = json.loads(result["body"])
print(body)
```

### API Endpoints

#### Generate with Faker Methods
```
GET /api?fields=name,email,address&count=2
```

Response:
```json
{
  "data": [
    {
      "name": "John Doe",
      "email": "john@example.com",
      "address": "123 Main St, City, State 12345"
    },
    {
      "name": "Jane Smith",
      "email": "jane@example.com",
      "address": "456 Oak Ave, Town, State 67890"
    }
  ],
  "count": 2
}
```

#### Generate with Parameterized Faker Methods
```
GET /api?fields=name,numerify(text=%27###%27)&count=2
```

Note: URL encoding is required - `'` becomes `%27`, ` ` becomes `%20`

Response:
```json
{
  "data": [
    {
      "name": "John Doe",
      "numerify": "847"
    },
    {
      "name": "Jane Smith",
      "numerify": "592"
    }
  ],
  "count": 2
}
```

Complex example with special characters:
```
GET /api?fields=name,numerify(text=%27AMD%20Ryzen%20%25%20%25%25##X%27)&count=1
```

Response:
```json
{
  "data": [
    {
      "name": "John Doe",
      "numerify": "amd ryzen 8 9563x"
    }
  ],
  "count": 1
}
```

#### Generate with Custom Data
```
GET /api?fields=name,department:[engineering,sales,marketing]&count=3
```

Response:
```json
{
  "data": [
    {
      "name": "John Doe",
      "department": "engineering"
    },
    {
      "name": "Jane Smith",
      "department": "sales"
    },
    {
      "name": "Bob Johnson",
      "department": "marketing"
    }
  ],
  "count": 3
}
```

#### Generate with Mixed Fields
```
GET /api?fields=name,numerify(text=%27###%27),status:[active,inactive]&count=1
```

Response:
```json
{
  "data": [
    {
      "name": "John Doe",
      "numerify": "592",
      "status": "active"
    }
  ],
  "count": 1
}
```

#### Generate with Mixed Fields
```
GET /api?fields=email,job,status:[active,inactive]&count=1
```

Response:
```json
{
  "data": [
    {
      "email": "user@example.com",
      "job": "Software Engineer",
      "status": "active"
    }
  ],
  "count": 1
}
```

### Query Parameters

- **fields** (required): Comma-separated list of field names
  - Use Faker method names (e.g., `name`, `email`, `address`, `company`, `job`)
  - Or custom data format: `fieldname:[value1,value2,value3]`
- **count** (optional, default: 1): Number of records to generate (max: 100)

### Lambda Deployment

1. Create a deployment package:
```bash
uv build
```

2. Deploy to AWS Lambda (function handler: `handler.lambda_handler`)

## Development

### Linting
```bash
make lint
```

### Code Formatting
```bash
make format
```

### Clean Up
```bash
make clean
```

## Project Structure

- `handler.py` - AWS Lambda handler that processes requests
- `faker_generator.py` - Core function for generating fake data dynamically
- `config.py` - Configuration settings
- `test_handler.py` - Unit tests
- `example.py` - Example usage demonstrations
- `pyproject.toml` - Project metadata and dependencies
- `Makefile` - Development tasks
- `.python-version` - Python version specification for UV

## Dependencies

- **faker** - Generate realistic fake data
- **pytest** (dev) - Testing framework
- **ruff** (dev) - Fast Python linter and formatter

## License

MIT
