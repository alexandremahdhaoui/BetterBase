# Copyright 2026 Alexandre Mahdhaoui
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from pymongo import MongoClient

from better_base.adapters.db_adapter_type import DbAdapterType


class MongoDbAdapter(DbAdapterType):

    def __init__(self, cnx_str, db_name, collection):
        self._db_client: MongoClient = MongoClient(cnx_str)
        self._db_client = self._db_client[db_name]
        self._db_client = self._db_client[collection]

    def find_one(self, filter_, projection):
        return self._db_client.find_one(projection, filter_)

    def insert_one(self, document):
        result = self._db_client.insert_one(document)
        return {
            'id': result.inserted_id,
            'acknowledged': result.acknowledged
        }

    def update_one(self, filter_, update):
        return self._db_client.update_one(filter_, update)

    def delete_one(self, filter_):
        return self._db_client.delete_one(filter_)

    # many:

    def find(self, filter_, projection):
        return self._db_client.find(projection, filter_)

    def insert_many(self, documents):
        result = self._db_client.insert_many(documents)
        return {
            'ids': result.inserted_ids,
            'acknowledged': result.acknowledged
        }

    def update_many(self, filter_, update):
        return self._db_client.update_many(filter_, update)

    def delete_many(self, filter_):
        return self._db_client.delete_many(filter_)
