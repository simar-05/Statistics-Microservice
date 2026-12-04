import urllib.request
import json
import time
import math

BASE_URL = "http://127.0.0.1:5002"
NUM_REQUESTS = 100


def send_request(endpoint, payload):
    request = urllib.request.Request(
        BASE_URL + endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    start = time.perf_counter()

    with urllib.request.urlopen(request, timeout=5) as response:
        result = json.loads(response.read().decode("utf-8"))

    elapsed = time.perf_counter() - start

    return result, elapsed


def print_results(name, correct, fast, response_times):
    print(f"\n--- {name} ---")
    print(f"Total requests: {NUM_REQUESTS}")
    print(f"Correct responses: {correct}/{NUM_REQUESTS}")
    print(f"Responses within 1 second: {fast}/{NUM_REQUESTS}")

    if response_times:
        average = sum(response_times) / len(response_times)
        print(f"Average response time: {average:.4f} seconds")

    print("Correctness:", "PASS" if correct == 100 else "FAIL")
    print("Performance:", "PASS" if fast >= 95 else "FAIL")


def test_statistics():
    correct = 0
    fast = 0
    response_times = []

    for i in range(1, NUM_REQUESTS + 1):
        numbers = list(range(1, i + 1))

        expected_total = i * (i + 1) // 2
        expected_average = (i + 1) / 2

        try:
            result, elapsed = send_request(
                "/statistics",
                {"numbers": numbers}
            )

            response_times.append(elapsed)

            if elapsed <= 1:
                fast += 1

            if (
                result["total"] == expected_total
                and math.isclose(
                    result["average"], expected_average
                )
            ):
                correct += 1

        except Exception as error:
            print(f"Request {i} failed: {error}")

    print_results(
        "Total and Average Test",
        correct, fast, response_times
    )


def test_completion():
    correct = 0
    fast = 0
    response_times = []

    for i in range(NUM_REQUESTS):
        completed = i
        total = 100
        expected_percentage = i

        try:
            result, elapsed = send_request(
                "/completion",
                {"completed": completed, "total": total}
            )

            response_times.append(elapsed)

            if elapsed <= 1:
                fast += 1

            if math.isclose(
                result["completion_percentage"],
                expected_percentage
            ):
                correct += 1

        except Exception as error:
            print(f"Request {i + 1} failed: {error}")

    print_results(
        "Completion Percentage Test",
        correct, fast, response_times
    )

    print("Reliability:", "PASS" if correct == 100 else "FAIL")


if __name__ == "__main__":
    test_statistics()
    test_completion()