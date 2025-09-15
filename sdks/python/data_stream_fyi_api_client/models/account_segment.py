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






T = TypeVar("T", bound="AccountSegment")



@_attrs_define
class AccountSegment:
    """ 
        Attributes:
            environment_id (Union[None, str]):
            company_code (Union[None, str]):
            account_number (Union[None, str]):
            account_code (Union[None, str]):
            account_description (Union[None, str]):
            structure_code (Union[None, str]):
            account_type_description (Union[None, str]):
            account_category (Union[None, str]):
            update_date (Union[None, Unset, datetime.datetime]):
            account_id (Union[Unset, int]):
            segment1 (Union[None, Unset, str]):
            segment2 (Union[None, Unset, str]):
            segment3 (Union[None, Unset, str]):
            segment4 (Union[None, Unset, str]):
            segment5 (Union[None, Unset, str]):
            segment6 (Union[None, Unset, str]):
            segment7 (Union[None, Unset, str]):
            segment8 (Union[None, Unset, str]):
            segment9 (Union[None, Unset, str]):
            segment10 (Union[None, Unset, str]):
            segment11 (Union[None, Unset, str]):
            segment12 (Union[None, Unset, str]):
     """

    environment_id: Union[None, str]
    company_code: Union[None, str]
    account_number: Union[None, str]
    account_code: Union[None, str]
    account_description: Union[None, str]
    structure_code: Union[None, str]
    account_type_description: Union[None, str]
    account_category: Union[None, str]
    update_date: Union[None, Unset, datetime.datetime] = UNSET
    account_id: Union[Unset, int] = UNSET
    segment1: Union[None, Unset, str] = UNSET
    segment2: Union[None, Unset, str] = UNSET
    segment3: Union[None, Unset, str] = UNSET
    segment4: Union[None, Unset, str] = UNSET
    segment5: Union[None, Unset, str] = UNSET
    segment6: Union[None, Unset, str] = UNSET
    segment7: Union[None, Unset, str] = UNSET
    segment8: Union[None, Unset, str] = UNSET
    segment9: Union[None, Unset, str] = UNSET
    segment10: Union[None, Unset, str] = UNSET
    segment11: Union[None, Unset, str] = UNSET
    segment12: Union[None, Unset, str] = UNSET





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, str]
        environment_id = self.environment_id

        company_code: Union[None, str]
        company_code = self.company_code

        account_number: Union[None, str]
        account_number = self.account_number

        account_code: Union[None, str]
        account_code = self.account_code

        account_description: Union[None, str]
        account_description = self.account_description

        structure_code: Union[None, str]
        structure_code = self.structure_code

        account_type_description: Union[None, str]
        account_type_description = self.account_type_description

        account_category: Union[None, str]
        account_category = self.account_category

        update_date: Union[None, Unset, str]
        if isinstance(self.update_date, Unset):
            update_date = UNSET
        elif isinstance(self.update_date, datetime.datetime):
            update_date = self.update_date.isoformat()
        else:
            update_date = self.update_date

        account_id = self.account_id

        segment1: Union[None, Unset, str]
        if isinstance(self.segment1, Unset):
            segment1 = UNSET
        else:
            segment1 = self.segment1

        segment2: Union[None, Unset, str]
        if isinstance(self.segment2, Unset):
            segment2 = UNSET
        else:
            segment2 = self.segment2

        segment3: Union[None, Unset, str]
        if isinstance(self.segment3, Unset):
            segment3 = UNSET
        else:
            segment3 = self.segment3

        segment4: Union[None, Unset, str]
        if isinstance(self.segment4, Unset):
            segment4 = UNSET
        else:
            segment4 = self.segment4

        segment5: Union[None, Unset, str]
        if isinstance(self.segment5, Unset):
            segment5 = UNSET
        else:
            segment5 = self.segment5

        segment6: Union[None, Unset, str]
        if isinstance(self.segment6, Unset):
            segment6 = UNSET
        else:
            segment6 = self.segment6

        segment7: Union[None, Unset, str]
        if isinstance(self.segment7, Unset):
            segment7 = UNSET
        else:
            segment7 = self.segment7

        segment8: Union[None, Unset, str]
        if isinstance(self.segment8, Unset):
            segment8 = UNSET
        else:
            segment8 = self.segment8

        segment9: Union[None, Unset, str]
        if isinstance(self.segment9, Unset):
            segment9 = UNSET
        else:
            segment9 = self.segment9

        segment10: Union[None, Unset, str]
        if isinstance(self.segment10, Unset):
            segment10 = UNSET
        else:
            segment10 = self.segment10

        segment11: Union[None, Unset, str]
        if isinstance(self.segment11, Unset):
            segment11 = UNSET
        else:
            segment11 = self.segment11

        segment12: Union[None, Unset, str]
        if isinstance(self.segment12, Unset):
            segment12 = UNSET
        else:
            segment12 = self.segment12


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "environmentId": environment_id,
            "companyCode": company_code,
            "accountNumber": account_number,
            "accountCode": account_code,
            "accountDescription": account_description,
            "structureCode": structure_code,
            "accountTypeDescription": account_type_description,
            "accountCategory": account_category,
        })
        if update_date is not UNSET:
            field_dict["updateDate"] = update_date
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if segment1 is not UNSET:
            field_dict["segment1"] = segment1
        if segment2 is not UNSET:
            field_dict["segment2"] = segment2
        if segment3 is not UNSET:
            field_dict["segment3"] = segment3
        if segment4 is not UNSET:
            field_dict["segment4"] = segment4
        if segment5 is not UNSET:
            field_dict["segment5"] = segment5
        if segment6 is not UNSET:
            field_dict["segment6"] = segment6
        if segment7 is not UNSET:
            field_dict["segment7"] = segment7
        if segment8 is not UNSET:
            field_dict["segment8"] = segment8
        if segment9 is not UNSET:
            field_dict["segment9"] = segment9
        if segment10 is not UNSET:
            field_dict["segment10"] = segment10
        if segment11 is not UNSET:
            field_dict["segment11"] = segment11
        if segment12 is not UNSET:
            field_dict["segment12"] = segment12

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_environment_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_id = _parse_environment_id(d.pop("environmentId"))


        def _parse_company_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        company_code = _parse_company_code(d.pop("companyCode"))


        def _parse_account_number(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_number = _parse_account_number(d.pop("accountNumber"))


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


        def _parse_structure_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        structure_code = _parse_structure_code(d.pop("structureCode"))


        def _parse_account_type_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_type_description = _parse_account_type_description(d.pop("accountTypeDescription"))


        def _parse_account_category(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_category = _parse_account_category(d.pop("accountCategory"))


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


        account_id = d.pop("accountId", UNSET)

        def _parse_segment1(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment1 = _parse_segment1(d.pop("segment1", UNSET))


        def _parse_segment2(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment2 = _parse_segment2(d.pop("segment2", UNSET))


        def _parse_segment3(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment3 = _parse_segment3(d.pop("segment3", UNSET))


        def _parse_segment4(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment4 = _parse_segment4(d.pop("segment4", UNSET))


        def _parse_segment5(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment5 = _parse_segment5(d.pop("segment5", UNSET))


        def _parse_segment6(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment6 = _parse_segment6(d.pop("segment6", UNSET))


        def _parse_segment7(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment7 = _parse_segment7(d.pop("segment7", UNSET))


        def _parse_segment8(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment8 = _parse_segment8(d.pop("segment8", UNSET))


        def _parse_segment9(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment9 = _parse_segment9(d.pop("segment9", UNSET))


        def _parse_segment10(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment10 = _parse_segment10(d.pop("segment10", UNSET))


        def _parse_segment11(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment11 = _parse_segment11(d.pop("segment11", UNSET))


        def _parse_segment12(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        segment12 = _parse_segment12(d.pop("segment12", UNSET))


        account_segment = cls(
            environment_id=environment_id,
            company_code=company_code,
            account_number=account_number,
            account_code=account_code,
            account_description=account_description,
            structure_code=structure_code,
            account_type_description=account_type_description,
            account_category=account_category,
            update_date=update_date,
            account_id=account_id,
            segment1=segment1,
            segment2=segment2,
            segment3=segment3,
            segment4=segment4,
            segment5=segment5,
            segment6=segment6,
            segment7=segment7,
            segment8=segment8,
            segment9=segment9,
            segment10=segment10,
            segment11=segment11,
            segment12=segment12,
        )

        return account_segment

