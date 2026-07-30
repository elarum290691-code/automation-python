from project_api import ProjectAPI


def test_update_project_positive():
    api = ProjectAPI()

    create_response = api.create_project("Old Project")

    assert create_response.status_code == 201

    project_id = create_response.json()["id"]

    update_response = api.update_project(
        project_id,
        "New Project"
    )

    assert update_response.status_code == 200

    get_response = api.get_project(project_id)

    assert get_response.status_code == 200

    project = get_response.json()

    assert project["id"] == project_id
    assert project["title"] == "New Project"


def test_update_project_negative():
    api = ProjectAPI()

    response = api.update_project(
        "00000000-0000-0000-0000-000000000000",
        "New Project"
    )

    assert response.status_code == 404

    data = response.json()

    assert data["error"] == "Not Found"
    assert data["message"] == "Проект не найден"
