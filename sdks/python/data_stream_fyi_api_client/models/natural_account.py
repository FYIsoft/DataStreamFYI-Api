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






T = TypeVar("T", bound="NaturalAccount")



@_attrs_define
class NaturalAccount:
    """ 
        Attributes:
            environment_id (Union[None, str]):
            account_code (Union[None, str]):
            account_description (Union[None, str]):
            account_type (Union[None, str]):
            update_date (Union[None, Unset, datetime.datetime]):
     """

    environment_id: Union[None, str]
    account_code: Union[None, str]
    account_description: Union[None, str]
    account_type: Union[None, str]
    update_date: Union[None, Unset, datetime.datetime] = UNSET





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, str]
        environment_id = self.environment_id

        account_code: Union[None, str]
        account_code = self.account_code

        account_description: Union[None, str]
        account_description = self.account_description

        account_type: Union[None, str]
        account_type = self.account_type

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
            "accountCode": account_code,
            "accountDescription": account_description,
            "accountType": account_type,
        })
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


        def _parse_account_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_code = _parse_account_code(d.pop("accountCode"))


        def _parse_account_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_description = _parse_account_description(d.pop("accountDescription"))


        def _parse_account_type(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_type = _parse_account_type(d.pop("accountType"))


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


        natural_account = cls(
            environment_id=environment_id,
            account_code=account_code,
            account_description=account_description,
            account_type=account_type,
            update_date=update_date,
        )

        return natural_account

