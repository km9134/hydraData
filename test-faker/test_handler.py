"""Test the Lambda handler."""

import json

from handler import generate_fake_data, lambda_handler


def test_generate_fake_data():
    result = generate_fake_data("name", "email")
    assert "name" in result
    assert "email" in result
    assert result["name"] != ""
    assert result["email"] != ""
    print(result)


def test_generate_fake_data_no_fields():
    result = generate_fake_data()
    assert result == {}
    print(result)


def test_lambda_handler_missing_fields():
    """Test that lambda_handler returns 400 when fields parameter is missing."""
    event = {"queryStringParameters": {}}
    result = lambda_handler(event, None)
    assert result["statusCode"] == 400
    body = json.loads(result["body"])
    assert "error" in body
    assert "fields parameter is required" in body["error"]
    print(result)


def test_lambda_handler_with_fields():
    """Test that lambda_handler returns 200 with valid fields."""
    event = {"queryStringParameters": {"fields": "name,email", "count": "1"}}
    result = lambda_handler(event, None)
    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert "data" in body
    assert len(body["data"]) == 1
    assert "name" in body["data"][0]
    assert "email" in body["data"][0]
    print(result)


def test_lambda_handler_with_count_greater_100():
    """Test that lambda_handler returns 400 with invalid count."""
    event = {"queryStringParameters": {"fields": "name,email", "count": "101"}}
    result = lambda_handler(event, None)
    assert result["statusCode"] == 400
    body = json.loads(result["body"])
    assert "error" in body
    assert "count parameter must be 100 or less" in body["error"]
    print(result)


def test_lambda_handler_with_fields_under_count_limit():
    """Test that lambda_handler returns 200 with valid fields and a count of 99."""
    event = {"queryStringParameters": {"fields": "name,email", "count": "99"}}
    result = lambda_handler(event, None)
    assert result["statusCode"] == 200
    body = json.loads(result["body"])
    assert "data" in body
    assert len(body["data"]) == 99
    assert "name" in body["data"][0]
    assert "email" in body["data"][0]
    print(result)


def test_generate_fake_data_with_custom_data():
    """Test that custom data field randomly selects from provided list."""
    result = generate_fake_data("names:[kyle,john,joe]")
    assert "names" in result
    assert result["names"] in ["kyle", "john", "joe"]
    print(result)


def test_generate_fake_data_mixed_faker_and_custom():
    """Test mixing Faker methods with custom data fields."""
    result = generate_fake_data("email", "department:[engineering,sales,marketing]")
    assert "email" in result
    assert "department" in result
    assert result["department"] in ["engineering", "sales", "marketing"]
    assert "@" in result["email"]  # Basic check that email was generated
    print(result)


def test_generate_fake_data_with_parameters():
    """Test Faker methods with parameters."""
    result = generate_fake_data("numerify(text='###')")
    assert "numerify" in result
    # Should return 3 digits
    assert len(result["numerify"]) == 3
    assert result["numerify"].isdigit()
    print(result)


def test_generate_fake_data_with_complex_parameters():
    """Test Faker methods with complex parameter values."""
    result = generate_fake_data("numerify(text='AMD Ryzen % %%##X')")
    assert "numerify" in result
    # Check that it contains AMD Ryzen (case-insensitive since Faker may normalize)
    assert "amd ryzen" in result["numerify"].lower()
    print(result)


def test_generate_fake_data_mixed_with_parameters():
    """Test mixing parameterized methods with regular methods and custom data."""
    result = generate_fake_data("name", "numerify(text='###')", "status:[active,inactive]")
    assert "name" in result
    assert "numerify" in result
    assert "status" in result
    assert result["status"] in ["active", "inactive"]
    print(result)


def test_generate_fake_data_mixed_with_parameters_two():
    """Test mixing parameterized methods with regular methods and custom data."""
    result = generate_fake_data("name", "ean(length=13)", "status:[active,inactive]")
    assert "name" in result
    assert "ean" in result
    assert len(result["ean"]) == 13
    assert "status" in result
    assert result["status"] in ["active", "inactive"]
    print(result)
