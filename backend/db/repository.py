from datetime import datetime

from backend.db.mongodb import mongodb

from backend.core.config import settings


class RecommendationRepository:

    def __init__(self):

        self.collection = (

            mongodb

            .get_database()

            [settings.COLLECTION_NAME]

        )

    def save(

        self,

        resource,

        recommendation,

        monitoring,

        anomaly,

    ):

        document = {

            "timestamp": datetime.utcnow(),

            "resource": resource.model_dump(),

            "monitoring": monitoring.model_dump(),

            "anomaly": anomaly.model_dump(),

            "recommendation": recommendation.model_dump(),

        }

        result = self.collection.insert_one(

            document

        )

        return str(result.inserted_id)