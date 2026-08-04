from .base import BaseConnector
from .models import RawArtifact


class DatabaseConnector(BaseConnector):

    name = "database"


    def connect(self, config):

        self.connection = config["connection"]



    def fetch(self, source):

        query = source["query"]

        cursor = (
            self.connection
            .cursor()
        )

        cursor.execute(query)

        rows = cursor.fetchall()


        return RawArtifact(

            source_type="database",

            location=query,

            content=rows,

            metadata={
                "rows":
                    len(rows)
            }
        )



    def close(self):

        if self.connection:
            self.connection.close()
