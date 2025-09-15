from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
from typing import cast, Union
from typing import Union
import datetime






T = TypeVar("T", bound="Environment")



@_attrs_define
class Environment:
    """ 
        Attributes:
            name (Union[None, str]):
            description (Union[None, str]):
            environment_id (Union[None, str]):
            id (Union[Unset, int]):
            enabled (Union[Unset, bool]):
            update_date (Union[None, Unset, datetime.datetime]):
     """

    name: Union[None, str]
    description: Union[None, str]
    environment_id: Union[None, str]
    id: Union[Unset, int] = UNSET
    enabled: Union[Unset, bool] = UNSET
    update_date: Union[None, Unset, datetime.datetime] = UNSET





    def to_dict(self) -> dict[str, Any]:
        name: Union[None, str]
        name = self.name

        description: Union[None, str]
        description = self.description

        environment_id: Union[None, str]
        environment_id = self.environment_id

        id = self.id

        enabled = self.enabled

        update_date: Union[None, Unset, str]
        if isinstance(self.update_date, Unset):
            update_date = UNSET
        elif isinstance(self.update_date, datetime.datetime):
            update_date = self.update_date.isoformat()
        else:
            update_date = self.update_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "description": description,
            "environmentId": environment_id,
        })
        if id is not UNSET:
            field_dict["id"] = id
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if update_date is not UNSET:
            field_dict["updateDate"] = update_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        name = _parse_name(d.pop("name"))


        def _parse_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        description = _parse_description(d.pop("description"))


        def _parse_environment_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_id = _parse_environment_id(d.pop("environmentId"))


        id = d.pop("id", UNSET)

        enabled = d.pop("enabled", UNSET)

        def _parse_update_date(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                update_date_type_0 = isoparse(data)



                return update_date_type_0
            except: # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        update_date = _parse_update_date(d.pop("updateDate", UNSET))


        environment = cls(
            name=name,
            description=description,
            environment_id=environment_id,
            id=id,
            enabled=enabled,
            update_date=update_date,
        )

        return environment

