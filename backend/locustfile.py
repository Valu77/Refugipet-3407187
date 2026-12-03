
from locust import HttpUser, task, between


class UsuarioRefugiPet(HttpUser):
    wait_time = between(1, 2)

    @task(3)
    def consultar_mascotas(self):
        self.client.get("/api/mascotas")

    @task(1)
    def consultar_documentacion(self):
        self.client.get("/openapi.json")
