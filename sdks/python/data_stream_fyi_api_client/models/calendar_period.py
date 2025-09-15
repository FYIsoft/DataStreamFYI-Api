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






T = TypeVar("T", bound="CalendarPeriod")



@_attrs_define
class CalendarPeriod:
    """ 
        Attributes:
            environment_id (Union[None, str]):
            calendar_code (Union[None, str]):
            period_type (Union[None, str]):
            period_start_date (datetime.datetime):
            period_end_date (datetime.datetime):
            period_type_description (Union[None, str]):
            period_description (Union[None, str]):
            calendar_id (Union[Unset, int]):
            period_year (Union[Unset, int]):
            period_number (Union[Unset, int]):
            period_unit (Union[Unset, int]):
            quarter_number (Union[Unset, int]):
            source_calendar_id (Union[None, Unset, str]):
     """

    environment_id: Union[None, str]
    calendar_code: Union[None, str]
    period_type: Union[None, str]
    period_start_date: datetime.datetime
    period_end_date: datetime.datetime
    period_type_description: Union[None, str]
    period_description: Union[None, str]
    calendar_id: Union[Unset, int] = UNSET
    period_year: Union[Unset, int] = UNSET
    period_number: Union[Unset, int] = UNSET
    period_unit: Union[Unset, int] = UNSET
    quarter_number: Union[Unset, int] = UNSET
    source_calendar_id: Union[None, Unset, str] = UNSET





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, str]
        environment_id = self.environment_id

        calendar_code: Union[None, str]
        calendar_code = self.calendar_code

        period_type: Union[None, str]
        period_type = self.period_type

        period_start_date = self.period_start_date.isoformat()

        period_end_date = self.period_end_date.isoformat()

        period_type_description: Union[None, str]
        period_type_description = self.period_type_description

        period_description: Union[None, str]
        period_description = self.period_description

        calendar_id = self.calendar_id

        period_year = self.period_year

        period_number = self.period_number

        period_unit = self.period_unit

        quarter_number = self.quarter_number

        source_calendar_id: Union[None, Unset, str]
        if isinstance(self.source_calendar_id, Unset):
            source_calendar_id = UNSET
        else:
            source_calendar_id = self.source_calendar_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "environmentId": environment_id,
            "calendarCode": calendar_code,
            "periodType": period_type,
            "periodStartDate": period_start_date,
            "periodEndDate": period_end_date,
            "periodTypeDescription": period_type_description,
            "periodDescription": period_description,
        })
        if calendar_id is not UNSET:
            field_dict["calendarId"] = calendar_id
        if period_year is not UNSET:
            field_dict["periodYear"] = period_year
        if period_number is not UNSET:
            field_dict["periodNumber"] = period_number
        if period_unit is not UNSET:
            field_dict["periodUnit"] = period_unit
        if quarter_number is not UNSET:
            field_dict["quarterNumber"] = quarter_number
        if source_calendar_id is not UNSET:
            field_dict["sourceCalendarId"] = source_calendar_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_environment_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_id = _parse_environment_id(d.pop("environmentId"))


        def _parse_calendar_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        calendar_code = _parse_calendar_code(d.pop("calendarCode"))


        def _parse_period_type(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        period_type = _parse_period_type(d.pop("periodType"))


        period_start_date = isoparse(d.pop("periodStartDate"))




        period_end_date = isoparse(d.pop("periodEndDate"))




        def _parse_period_type_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        period_type_description = _parse_period_type_description(d.pop("periodTypeDescription"))


        def _parse_period_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        period_description = _parse_period_description(d.pop("periodDescription"))


        calendar_id = d.pop("calendarId", UNSET)

        period_year = d.pop("periodYear", UNSET)

        period_number = d.pop("periodNumber", UNSET)

        period_unit = d.pop("periodUnit", UNSET)

        quarter_number = d.pop("quarterNumber", UNSET)

        def _parse_source_calendar_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        source_calendar_id = _parse_source_calendar_id(d.pop("sourceCalendarId", UNSET))


        calendar_period = cls(
            environment_id=environment_id,
            calendar_code=calendar_code,
            period_type=period_type,
            period_start_date=period_start_date,
            period_end_date=period_end_date,
            period_type_description=period_type_description,
            period_description=period_description,
            calendar_id=calendar_id,
            period_year=period_year,
            period_number=period_number,
            period_unit=period_unit,
            quarter_number=quarter_number,
            source_calendar_id=source_calendar_id,
        )

        return calendar_period

