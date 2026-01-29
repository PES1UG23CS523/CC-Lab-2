from locust import HttpUser, task, between

class MyEventsUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def view_my_events(self):
        with self.client.get(
            "/my-events?user=locust_user",
            name="/my-events",
            catch_response=True
        ) as response:
            response.success() if response.status_code == 200 \
                else response.failure(f"Status {response.status_code}")
