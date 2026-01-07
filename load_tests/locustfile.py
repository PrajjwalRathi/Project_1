from locust import HttpUser, task, between, LoadTestShape

class APIUser(HttpUser):
    # Target: ReqRes (Public API)
    host = "https://reqres.in"
    wait_time = between(1, 3)

    @task(3)
    def get_users(self):
        """
        Simulate getting list of users.
        Assertion 1: Status Code is 200
        """
        with self.client.get("/api/users?page=2", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Expected 200, got {response.status_code}")

    @task(1)
    def create_user(self):
        """
        Simulate creating a user.
        Assertion 2: Response time < 2 seconds
        """
        payload = {"name": "morpheus", "job": "leader"}
        with self.client.post("/api/users", json=payload, catch_response=True) as response:
            # Check Status Code
            if response.status_code != 201:
                response.failure(f"Expected 201, got {response.status_code}")
            # Check Response Time
            elif response.elapsed.total_seconds() > 2.0:
                 response.failure(f"Too slow! Took {response.elapsed.total_seconds()}s")
            else:
                response.success()

# STRICT REQUIREMENT: "Ramp-up configuration" demonstrated in script
class StagesShape(LoadTestShape):
    """
    A simple load test shape to demonstrate ramp-up and ramp-down automatically.
    """
    stages = [
        {"duration": 10, "users": 10, "spawn_rate": 5},  # Ramp up to 10 users
        {"duration": 30, "users": 50, "spawn_rate": 10}, # Ramp up to 50 users
        {"duration": 60, "users": 100, "spawn_rate": 20},# Ramp up to 100 users
        {"duration": 70, "users": 0, "spawn_rate": 20},  # Ramp down to 0
    ]

    def tick(self):
        run_time = self.get_run_time()
        for stage in self.stages:
            if run_time < stage["duration"]:
                tick_data = (stage["users"], stage["spawn_rate"])
                return tick_data
        return None