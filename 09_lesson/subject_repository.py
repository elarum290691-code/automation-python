from sqlalchemy import text

from db import Session


class SubjectRepository:

    def get_all_subjects(self):
        with Session() as session:
            result = session.execute(
                text(
                    """
                    SELECT subject_id, subject_title
                    FROM subject
                    ORDER BY subject_id
                    """
                )
            )
            return result.mappings().all()

    def get_subject_by_id(self, subject_id):
        with Session() as session:
            result = session.execute(
                text(
                    """
                    SELECT subject_id, subject_title
                    FROM subject
                    WHERE subject_id = :subject_id
                    """
                ),
                {"subject_id": subject_id},
            )
            return result.mappings().first()

    def create_subject(self, title):
        with Session() as session:
            result = session.execute(
                text(
                    """
                    INSERT INTO subject (subject_title)
                    VALUES (:title)
                    RETURNING subject_id
                    """
                ),
                {"title": title},
            )

            subject_id = result.scalar()

            session.commit()

            return subject_id

    def update_subject(self, subject_id, new_title):
        with Session() as session:
            session.execute(
                text(
                    """
                    UPDATE subject
                    SET subject_title = :title
                    WHERE subject_id = :subject_id
                    """
                ),
                {
                    "title": new_title,
                    "subject_id": subject_id,
                },
            )
            session.commit()

    def delete_subject(self, subject_id):
        with Session() as session:
            session.execute(
                text(
                    """
                    DELETE FROM subject
                    WHERE subject_id = :subject_id
                    """
                ),
                {"subject_id": subject_id},
            )
            session.commit()
