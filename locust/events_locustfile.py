from locust import HttpUser, task, between

class EventsUser(HttpUser):
    # Reduced aggressive load for stable benchmarking
    wait_time = between(2, 4)

    def on_start(self):
        # Initialize user once
        self.user = "locust_user"

    @task
    def view_events(self):
        self.client.get(
            "/events",
            params={"user": self.user},
            name="/events"
        )
