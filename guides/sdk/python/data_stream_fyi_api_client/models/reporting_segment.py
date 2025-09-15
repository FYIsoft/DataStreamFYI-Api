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






T = TypeVar("T", bound="ReportingSegment")



@_attrs_define
class ReportingSegment:
    """ 
        Attributes:
            environment_id (Union[None, str]):
            value (Union[None, str]):
            name (Union[None, str]):
            segment_type (Union[None, str]):
            structure_code (Union[None, Unset, str]):
            update_date (Union[None, Unset, datetime.datetime]):
     """

    environment_id: Union[None, str]
    value: Union[None, str]
    name: Union[None, str]
    segment_type: Union[None, str]
    structure_code: Union[None, Unset, str] = UNSET
    update_date: Union[None, Unset, datetime.datetime] = UNSET





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, str]
        environment_id = self.environment_id

        value: Union[None, str]
        value = self.value

        name: Union[None, str]
        name = self.name

        segment_type: Union[None, str]
        segment_type = self.segment_type

        structure_code: Union[None, Unset, str]
        if isinstance(self.structure_code, Unset):
            structure_code = UNSET
        else:
            structure_code = self.structure_code

        update_date: Union[None, Unset, str]
        if isinstance(self.update_date, Unset):
            update_date = UNSET
        elif isinstance(self.update_date, datetime.datetime):
            update_date = self.update_date.isoformat()
        else:
            update_date = self.update_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "environmentId": environment_id,
            "value": value,
            "name": name,
            "segmentType": segment_type,
        })
        if structure_code is not UNSET:
            field_dict["structureCode"] = structure_code
        if update_date is not UNSET:
            field_dict["updateDate"] = update_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_environment_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_id = _parse_environment_id(d.pop("environmentId"))


        def _parse_value(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        value = _parse_value(d.pop("value"))


        def _parse_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        name = _parse_name(d.pop("name"))


        def _parse_segment_type(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        segment_type = _parse_segment_type(d.pop("segmentType"))


        def _parse_structure_code(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        structure_code = _parse_structure_code(d.pop("structureCode", UNSET))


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


        reporting_segment = cls(
            environment_id=environment_id,
            value=value,
            name=name,
            segment_type=segment_type,
            structure_code=structure_code,
            update_date=update_date,
        )

        return reporting_segment

