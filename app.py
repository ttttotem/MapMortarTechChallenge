from flask import Flask, request
from models import WeatherReport, CreateWeatherReportRequest
from datetime import datetime

app = Flask(__name__)

database: dict[str, list[WeatherReport]] = {}

success_message = {"message": "Success"}


@app.route("/create-weather-report", methods=["POST"])
def create_weather_report():
    try:
        new_weather_report = CreateWeatherReportRequest(**request.json).model_dump()
    except ValueError as error:
        return {"error": str(error)}, 400

    new_weather_report = WeatherReport(timestamp=datetime.now(), **new_weather_report)
    city_name = new_weather_report.city_name.lower()
    if city_name in database:
        database[city_name].append(new_weather_report)
    else:
        database[city_name] = [new_weather_report]
    return success_message, 201


@app.route("/get-latest-weather-report/<city_name>", methods=["GET"])
def get_latest_weather_report(city_name):
    latest_report = fetch_latest_report(city_name)
    if not latest_report:
        return {"message": f"No reports found for {city_name}"}, 404
    return latest_report.model_dump(mode="json"), 200


def fetch_latest_report(city_name: str) -> WeatherReport | None:
    city = city_name.lower()
    if city not in database.keys():
        return None
    reports_for_city = database[city]
    return reports_for_city[len(reports_for_city) - 1]


@app.route("/get-all-reports", methods=["GET"])
def get_all_reports():
    all_reports = []
    for city_name in database.keys():
        all_reports.append(fetch_latest_report(city_name))
    return [report.model_dump(mode="json") for report in all_reports], 200


@app.route("/update-latest-report", methods=["PUT"])
def upsert_latest_report():
    try:
        new_weather_report = CreateWeatherReportRequest(**request.json).model_dump()
    except ValueError as error:
        return {"error": str(error)}, 400

    new_weather_report = WeatherReport(timestamp=datetime.now(), **new_weather_report)
    city_name = new_weather_report.city_name.lower()
    if city_name in database:
        # Replace the existing latest report
        database[city_name].pop()
        database[city_name].append(new_weather_report)
    else:
        # There is no existing latest report so just insert
        database[city_name] = [new_weather_report]
    return success_message, 201


@app.route("/delete-reports/<city_name>", methods=["DELETE"])
def delete_reports(city_name):
    city = city_name.lower()
    if city not in database.keys():
        return success_message, 200
    del database[city]
    return success_message, 200


if __name__ == "__main__":
    with app.app_context():
        app.run(debug=True)
