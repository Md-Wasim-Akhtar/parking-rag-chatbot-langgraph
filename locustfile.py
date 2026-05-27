from locust import HttpUser, task


class ParkingUser(HttpUser):

    @task
    def chatbot(self):

        self.client.post(
            "/chat",
            json={
                "message": "What are parking charges?"
            }
        )

    @task
    def reservation(self):

        self.client.post(
            "/chat",
            json={
                "message": "I want to reserve parking"
            }
        )