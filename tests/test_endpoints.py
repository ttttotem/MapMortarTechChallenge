import json

valid_create_weather_report_payload_1 = {
    "city_name": "London",
    "temperature": 15,
    "condition": "sunny",
}
valid_create_weather_report_payload_2 = {
    "city_name": "Glasgow",
    "temperature": -5,
    "condition": "rainy",
}


def populate_db(client):
    client.post(
        "/create-weather-report",
        data=json.dumps(valid_create_weather_report_payload_1),
        content_type="application/json",
    )
    client.post(
        "/create-weather-report",
        data=json.dumps(valid_create_weather_report_payload_2),
        content_type="application/json",
    )


def test_create_weather_report(client):
    response = client.post(
        "/create-weather-report",
        data=json.dumps(valid_create_weather_report_payload_1),
        content_type="application/json",
    )

    assert response.status_code == 201


def test_create_weather_report_missing_request(client):
    response = client.post(
        "/create-weather-report",
        data=json.dumps({}),
        content_type="application/json",
    )

    assert response.status_code == 400
    resp = response.get_json()
    assert "Field required" in resp["error"]


def test_create_weather_report_invalid_temperature(client):
    payload = valid_create_weather_report_payload_1.copy()
    payload["temperature"] = -400
    response = client.post(
        "/create-weather-report",
        data=json.dumps(payload),
        content_type="application/json",
    )

    assert response.status_code == 400
    resp = response.get_json()
    assert "temperature cannot be below absolute zero" in resp["error"]


def test_get_latest_weather_report(client):
    populate_db(client)
    response = client.get(
        "/get-latest-weather-report/London",
        content_type="application/json",
    )
    assert response.status_code == 200
    resp = response.get_json()
    assert resp["city_name"] == valid_create_weather_report_payload_1["city_name"]
    assert resp["temperature"] == valid_create_weather_report_payload_1["temperature"]
    assert resp["condition"] == valid_create_weather_report_payload_1["condition"]
    assert resp["timestamp"]


def test_get_latest_weather_report_missing(client):
    populate_db(client)
    response = client.get(
        "/get-latest-weather-report/Paris",
        content_type="application/json",
    )
    assert response.status_code == 404


def test_get_latest_weather_report_invalid(client):
    populate_db(client)
    response = client.get(
        "/get-latest-weather-report/1",
        content_type="application/json",
    )
    assert response.status_code == 404
