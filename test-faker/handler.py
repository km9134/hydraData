"""AWS Lambda handler for Faker API."""

import json
from typing import Any

from faker_generator import generate_fake_data


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    """
    AWS Lambda handler that generates fake data using dynamic Faker methods.

    Args:
        event: Lambda event containing query parameters
               - fields: comma-separated list of faker methods (e.g., "name,email,address")
               - count: number of fake data objects to generate (default: 1, max: 100)
        context: Lambda context object

    Returns:
        dict with statusCode and body containing JSON fake data
    """
    try:
        # Get query parameters
        query_params = event.get("queryStringParameters") or {}
        fields = query_params.get("fields")
        count = int(query_params.get("count", "1"))

        if count > 100:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "count parameter must be 100 or less."}),
            }

        if not fields:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "fields parameter is required."}),
            }

        # Parse fields from comma-separated string
        field_list = [f.strip() for f in fields.split(",") if f.strip()]

        if not field_list:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Fields not comma-separated properly."}),
            }

        # Generate fake data using the dynamic function
        result = []
        for _ in range(count):
            fake_obj = generate_fake_data(*field_list)
            result.append(fake_obj)

        return {
            "statusCode": 200,
            "headers": {"Content-Type": "application/json"},
            "body": json.dumps({"data": result, "count": len(result)}),
        }

    except ValueError as e:
        return {
            "statusCode": 400,
            "body": json.dumps({"error": f"Invalid parameters: {str(e)}"}),
        }
    except Exception as e:
        return {
            "statusCode": 500,
            "body": json.dumps({"error": str(e)}),
        }
