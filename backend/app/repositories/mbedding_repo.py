# backend/app/repositories/embedding_repo.py

class EmbeddingRepository:

    def __init__(self, db):
        self.collection = db["embeddings"]

    async def insert_embeddings(self, embeddings: list):
        await self.collection.insert_many(embeddings)

    async def get_embeddings_by_project(self, project_id: str):
        return await self.collection.find(
            {"project_id": project_id}
        ).to_list(length=None)

    async def delete_embeddings_by_project(self, project_id: str):
        await self.collection.delete_many(
            {"project_id": project_id}
        )