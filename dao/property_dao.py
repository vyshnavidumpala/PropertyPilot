import sqlite3
from model.property import Property


class PropertyDAO:

    def __init__(self):
        self.connection = sqlite3.connect("propertypilot.db")
        self.create_table()

    def create_table(self):
        cursor = self.connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS properties (
                property_id TEXT PRIMARY KEY,
                owner_name TEXT NOT NULL,
                location TEXT NOT NULL,
                price REAL NOT NULL,
                property_type TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)

        self.connection.commit()

    def add_property(self, property_data):

        cursor = self.connection.cursor()

        cursor.execute("""
            INSERT INTO properties
            (property_id, owner_name, location, price, property_type, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            property_data.property_id,
            property_data.owner_name,
            property_data.location,
            property_data.price,
            property_data.property_type,
            property_data.status
        ))

        self.connection.commit()

    def get_all_properties(self):

        cursor = self.connection.cursor()

        cursor.execute("""
            SELECT property_id, owner_name, location,
                   price, property_type, status
            FROM properties
        """)

        rows = cursor.fetchall()

        properties = []

        for row in rows:
            property_data = Property(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5]
            )

            properties.append(property_data)

        return properties

    def find_property_by_id(self, property_id):

        cursor = self.connection.cursor()

        cursor.execute("""
            SELECT property_id, owner_name, location,
                   price, property_type, status
            FROM properties
            WHERE property_id = ?
        """, (property_id,))

        row = cursor.fetchone()

        if row:
            return Property(
                row[0],
                row[1],
                row[2],
                row[3],
                row[4],
                row[5]
            )

        return None

    def update_property(self, property_data):

        cursor = self.connection.cursor()

        cursor.execute("""
            UPDATE properties
            SET owner_name = ?,
                location = ?,
                price = ?,
                property_type = ?,
                status = ?
            WHERE property_id = ?
        """, (
            property_data.owner_name,
            property_data.location,
            property_data.price,
            property_data.property_type,
            property_data.status,
            property_data.property_id
        ))

        self.connection.commit()

        return cursor.rowcount > 0

    def delete_property(self, property_id):

        cursor = self.connection.cursor()

        cursor.execute("""
            DELETE FROM properties
            WHERE property_id = ?
        """, (property_id,))

        self.connection.commit()

        return cursor.rowcount