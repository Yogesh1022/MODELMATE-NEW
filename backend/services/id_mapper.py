# import json
# import os
# import logging

# logger = logging.getLogger(__name__)

# from typing import Optional

# class IDMapper:
#     """
#     A simple two-way mapping between sequential integer IDs used by FAISS
#     and the unique string-based _id fields from MongoDB.
#     """
#     def __init__(self, mapping_file_path: str = "faiss_id_map.json"):
#         self.mapping_file_path = mapping_file_path
#         self.int_to_mongo: Dict[int, str] = {}
#         self.mongo_to_int: Dict[str, int] = {}
#         self.next_id = 0
#         self.load_mapping()

#     def load_mapping(self):
#         """Loads the ID mapping from a JSON file."""
#         if os.path.exists(self.mapping_file_path):
#             try:
#                 with open(self.mapping_file_path, 'r') as f:
#                     data = json.load(f)
#                     self.int_to_mongo = {int(k): v for k, v in data.get("int_to_mongo", {}).items()}
#                     self.mongo_to_int = data.get("mongo_to_int", {})
#                     self.next_id = data.get("next_id", 0)
#                 logger.info(f"ID mapping loaded successfully from {self.mapping_file_path}.")
#             except (json.JSONDecodeError, IOError) as e:
#                 logger.error(f"Error loading ID mapping file: {e}. Starting fresh.")
#         else:
#             logger.info("No ID mapping file found. A new one will be created.")

#     def save_mapping(self):
#         """Saves the current ID mapping to a JSON file."""
#         data = {
#             "int_to_mongo": self.int_to_mongo,
#             "mongo_to_int": self.mongo_to_int,
#             "next_id": self.next_id
#         }
#         try:
#             with open(self.mapping_file_path, 'w') as f:
#                 json.dump(data, f, indent=4)
#         except IOError as e:
#             logger.error(f"Could not save ID mapping file: {e}")

#     def add_id(self, mongo_id: str) -> int:
#         """Adds a new MongoDB ID to the map and returns its new integer ID."""
#         if mongo_id in self.mongo_to_int:
#             return self.mongo_to_int[mongo_id]
        
#         faiss_id = self.next_id
#         self.int_to_mongo[faiss_id] = mongo_id
#         self.mongo_to_int[mongo_id] = faiss_id
#         self.next_id += 1
#         self.save_mapping()
#         return faiss_id

#     def get_mongo_id(self, faiss_id: int) -> Optional[str]:
#         """Gets the MongoDB ID corresponding to a FAISS integer ID."""
#         return self.int_to_mongo.get(faiss_id)


import json
import os
import logging
from typing import Dict, Optional

logger = logging.getLogger(__name__)

# Define the path for the mapping file and the directory it resides in
DATA_DIR = "data"
ID_MAP_PATH = os.path.join(DATA_DIR, "faiss_id_map.json")

class IDMapper:
    """
    A simple two-way mapping between sequential integer IDs (used by FAISS)
    and unique string-based _id fields (from MongoDB).
    This mapping is persisted to a JSON file.
    """
    def __init__(self, mapping_file_path: str = ID_MAP_PATH):
        self.mapping_file_path = mapping_file_path
        self.int_to_mongo: Dict[int, str] = {}
        self.mongo_to_int: Dict[str, int] = {}
        self.next_id: int = 0
        self._load_mapping()

    def _ensure_data_dir(self):
        """Ensures the data directory exists before loading or saving."""
        if not os.path.exists(DATA_DIR):
            os.makedirs(DATA_DIR)

    def _load_mapping(self):
        """Loads the ID mapping from the JSON file."""
        self._ensure_data_dir()
        if os.path.exists(self.mapping_file_path):
            try:
                with open(self.mapping_file_path, 'r') as f:
                    data = json.load(f)
                    # JSON keys are always strings, so we must convert them back to integers
                    self.int_to_mongo = {int(k): v for k, v in data.get("int_to_mongo", {}).items()}
                    self.mongo_to_int = data.get("mongo_to_int", {})
                    self.next_id = data.get("next_id", 0)
                logger.info(f"ID mapping loaded from {self.mapping_file_path}")
            except (json.JSONDecodeError, IOError, TypeError) as e:
                logger.error(f"Error loading ID mapping file: {e}. Starting fresh.")
        else:
            logger.info("No ID mapping file found. A new one will be created.")

    def _save_mapping(self):
        """Saves the current ID mapping to the JSON file."""
        data = {
            "int_to_mongo": self.int_to_mongo,
            "mongo_to_int": self.mongo_to_int,
            "next_id": self.next_id
        }
        try:
            with open(self.mapping_file_path, 'w') as f:
                json.dump(data, f, indent=4)
        except IOError as e:
            logger.error(f"Could not save ID mapping file: {e}")

    def add_id(self, mongo_id: str) -> int:
        """
        Adds a new MongoDB ID to the map and returns its corresponding integer ID.
        If the ID already exists, it returns the existing integer ID.
        """
        if mongo_id in self.mongo_to_int:
            return self.mongo_to_int[mongo_id]
        
        faiss_id = self.next_id
        self.int_to_mongo[faiss_id] = mongo_id
        self.mongo_to_int[mongo_id] = faiss_id
        self.next_id += 1
        self._save_mapping()
        return faiss_id

    def get_mongo_id(self, faiss_id: int) -> Optional[str]:
        """Gets the MongoDB ID corresponding to a FAISS integer ID."""
        return self.int_to_mongo.get(faiss_id)

# Create a single instance to be used across the application
id_mapper = IDMapper()
