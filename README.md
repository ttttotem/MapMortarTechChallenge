TechChallenge for MapMortar, flask + pydantic CRUD app 

Thoughts / Assumptions:

- No real reason to keep previous reports at the moment, but "Delete all weather reports for a specific city" implies we should keep previous reports
- Upsert for the PUT request
- Temperature to nearest degree
- Temperature must be above -273

Next Steps:
- Use a real database
- Errors could be formatted better
- Add a docker file + docker compose
- Add more tests
- Add a swagger UI
- Add logging
- Think about authentication

To install:
```
pipenv install
```

To run:
```
python app.py
```

To test:
```
pytest tests
```

Example requests:

Add a weather report for a city
```
curl -X POST "http://localhost:5000/create-weather-report" -H "Content-Type: application/json" -d '{"city_name": "Glasgow", "temperature": 1, "condition": "sunny" }'
```

Retrieve the latest weather report for a given city
```
curl -X GET "http://localhost:5000/get-latest-weather-report/Glasgow"
```

Retrieve a summary of all cities currently in the system with their latest weather conditions
```
curl -X GET "http://localhost:5000/get-all-reports"
```

Update the latest weather report for a specific city
```
curl -X PUT "http://localhost:5000/update-latest-report" -H "Content-Type: application/json" -d '{"city_name": "Glasgow", "temperature": 17, "condition": "rainy" }'
```

Delete all weather reports for a specific city
```
curl -X DELETE "http://localhost:5000/delete-reports/glasgow"
```