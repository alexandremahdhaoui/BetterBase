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

from better_base.adapters.mongo_db_adapter import MongoDbAdapter
from better_base.utils.subscriptable_class import Subscriptable


class DbAdapter(Subscriptable):
    mongo_db = MongoDbAdapter

    def __iter__(self):
        self._n_iter = -1
        self._max_iter = len(self._dict())
        return self

    def __next__(self):
        self._n_iter += 1
        if self._n_iter <= self._max_iter:
            return list(self._dict().keys())[self._n_iter]
        raise StopIteration
