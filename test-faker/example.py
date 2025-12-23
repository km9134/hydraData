"""Example usage of the Faker Lambda API."""

import json

from handler import generate_fake_data, lambda_handler


def main():
    """Run example requests."""
    print("=" * 60)
    print("Direct function usage with generate_fake_data():")
    print("=" * 60)

    # Example 1: Direct function call
    data = generate_fake_data("name", "age", "email")
    print(json.dumps(data, indent=2))

    print("\n" + "=" * 60)
    print("Lambda handler with dynamic fields:")
    print("=" * 60)

    examples = [
        {"fields": "name,email,address", "count": "2"},
        {"fields": "company,domain_name,phone_number", "count": "1"},
        {"fields": "name,job", "count": "3"},
        {"fields": "country,city,postcode", "count": "2"},
    ]

    for params in examples:
        event = {"queryStringParameters": params}
        result = lambda_handler(event, None)

        fields = params.get("fields", "unknown")
        print(f"\n{'=' * 60}")
        print(f"Fields: {fields}")
        print(f"{'=' * 60}")
        print(json.dumps(json.loads(result["body"]), indent=2))


if __name__ == "__main__":
    main()
