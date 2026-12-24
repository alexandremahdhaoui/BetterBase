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

from abc import ABC


class Subscriptable(ABC):
    """
    Usage:
        Create a class inheriting from Subscriptable.
    """

    def __class_getitem__(cls, item):
        return cls._dict()[item]

    @classmethod
    def _dict(cls):
        return {k: v for k, v in cls.__dict__.items() if not k.startswith('_')}
