from locust import HttpUser, task, between

class MonolithUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def checkout(self):
        self.client.get("/checkout")
