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

import typing
from abc import ABC

from better_base.adapters.db_adapter import DbAdapter
from better_base.adapters.db_adapter_type import DbAdapterType


class Bootstrap(ABC):
    _name: str
    _db_adapter: DbAdapter = DbAdapter
    _meta_conf: dict
    _namespace = typing.Mapping[str, typing.Any]

    @classmethod
    def config_new_app(cls, *default_conf):
        adapter = cls._get_config_adapter()
        adapter.insert_many(default_conf)

    @classmethod
    def bootstrap(cls):
        """
        Bootstrap.bootstrap() will assume configs already exists in db.
        Default config will be provided by BetterManager
        """
        adapter = cls._get_config_adapter()
        cursor = adapter.find()
        for config in cursor:
            cls._namespace[config['name']]['config'] = config

    @classmethod
    def _get_adapter(cls, cnx_str, db_type, db_name, collection) -> DbAdapterType:
        adapter: DbAdapterType = cls._db_adapter[db_type]
        return adapter.__init__(cnx_str=cnx_str, db_name=db_name, collection=collection)

    @classmethod
    def _get_config_adapter(cls):
        return cls._get_adapter(**cls._meta_conf['bootstrap'])
