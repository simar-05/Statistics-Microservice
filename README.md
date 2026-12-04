# Statistics Microservice

## Overview

This microservice calculates the total and average of a
list of numbers and the completion percentage of items
using a REST API.

## Installation and Setup

Clone the repository and navigate into the project directory.

Create and activate a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Start the microservice:

```bash
python app.py
```

The service runs at http://127.0.0.1:5002.

## Communication Contract

### Endpoint 1: Calculate Total and Average

#### How to Request Data

Send an HTTP POST request to:

http://127.0.0.1:5002/statistics

Include the Content-Type: application/json header.

The request body must contain a non-empty list of numbers.

Example request:

```json
{
    "numbers": [10, 20, 30]
}
```

Example programmatic request using Python:

```python
import requests

response = requests.post(
    "http://127.0.0.1:5002/statistics",
    json={"numbers": [10, 20, 30]},
    timeout=5
)

print(response.json())
```

#### How to Receive Data

A successful request returns HTTP status 200 with
the total and average in JSON format.

Example response:

```json
{
    "total": 60,
    "average": 20.0
}
```

An empty list returns HTTP status 400:

```json
{
    "error": "List of numbers is empty"
}
```

Invalid numerical inputs also return HTTP status 400.

### Endpoint 2: Calculate Completion Percentage

#### How to Request Data

Send an HTTP POST request to:

http://127.0.0.1:5002/completion

Include the Content-Type: application/json header.

The request body must contain:

- `completed`: Number of completed items.
- `total`: Total number of items.

Both values must be non-negative integers, and the
completed count cannot exceed the total count.

Example request:

```json
{
    "completed": 8,
    "total": 10
}
```

Example programmatic request using Python:

```python
import requests

response = requests.post(
    "http://127.0.0.1:5002/completion",
    json={"completed": 8, "total": 10},
    timeout=5
)

print(response.json())
```

#### How to Receive Data

A successful request returns HTTP status 200 with
the completion percentage in JSON format.

Example response:

```json
{
    "completion_percentage": 80.0
}
```

If no items are completed, the service returns 0.0.
If the total number of items is zero, the service
returns 0 to avoid division by zero.

Invalid counts return HTTP status 400:

```json
{
    "error": "Invalid completed or total count"
}
```

### Client Dependencies

The Python client examples require the requests package:

```bash
pip install requests
```

## Testing

With the microservice running, execute:

```bash
python test_service.py
```

The test program sends 100 requests to each endpoint.

### Test Results

| Metric | Statistics | Completion |
|---|---|---|
| Correct responses | 100/100 | 100/100 |
| Responses within 1 second | 100/100 | 100/100 |
| Average response time | 0.0014 s | 0.0011 s |

All functional tests and automated accuracy,
performance, and reliability tests passed locally.
