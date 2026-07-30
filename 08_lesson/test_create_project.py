from project_api import ProjectAPI


def test_create_project_positive():
    api = ProjectAPI()

    response = api.create_project("Autotest Project")

    assert response.status_code == 201

    data = response.json()

    assert "id" in data
    assert data["id"] != ""


def test_create_project_negative():
    api = ProjectAPI()

    response = api.create_project("")

    assert response.status_code == 400

    data = response.json()

    assert data["error"] == "Bad Request"
    assert "title should not be empty" in data["message"]
