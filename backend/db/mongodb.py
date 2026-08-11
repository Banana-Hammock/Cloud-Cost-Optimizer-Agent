from pymongo import MongoClient

from backend.core.config import settings


class MongoDB:

    def __init__(self):

        self.client = MongoClient(

            settings.MONGODB_URI

        )

        self.database = self.client[

            settings.DATABASE_NAME

        ]

    def get_database(self):

        return self.database


mongodb = MongoDB()