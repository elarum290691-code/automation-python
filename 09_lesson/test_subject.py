from subject_repository import SubjectRepository

repository = SubjectRepository()


def test_get_all_subjects():
    subjects = repository.get_all_subjects()

    assert len(subjects) > 0


def test_get_subject_by_id():
    subject = repository.get_subject_by_id(1)

    assert subject is not None
    assert subject["subject_id"] == 1


def test_create_subject():
    subject_id = repository.create_subject("Автотест")

    print(f"\nСоздан subject_id = {subject_id}")

    subject = repository.get_subject_by_id(subject_id)

    print(f"Полученная запись = {subject}")

    assert subject is not None

    repository.delete_subject(subject_id)


def test_update_subject():
    subject_id = repository.create_subject("Python")

    repository.update_subject(subject_id, "Python QA")

    subject = repository.get_subject_by_id(subject_id)

    assert subject["subject_title"] == "Python QA"

    repository.delete_subject(subject_id)


def test_delete_subject():
    subject_id = repository.create_subject("Удалить")

    repository.delete_subject(subject_id)

    subject = repository.get_subject_by_id(subject_id)

    assert subject is None
