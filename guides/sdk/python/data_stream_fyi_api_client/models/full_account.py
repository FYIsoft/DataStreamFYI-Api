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






T = TypeVar("T", bound="FullAccount")



@_attrs_define
class FullAccount:
    """ 
        Attributes:
            environment_id (Union[None, str]):
            structure_code (Union[None, str]):
            account_code (Union[None, str]):
            account_description (Union[None, str]):
            currency_code (Union[None, str]):
            company_code (Union[None, str]):
            account_key (Union[None, str]):
            original_account_code (Union[None, str]):
            account_number (Union[None, str]):
            account_type_description (Union[None, str]):
            account_category (Union[None, str]):
            account_id (Union[Unset, int]):
            account_type (Union[Unset, int]):
            account_status (Union[Unset, int]):
            debit_credit_type (Union[Unset, int]):
            reference01 (Union[None, Unset, str]):
            reference02 (Union[None, Unset, str]):
            reference03 (Union[None, Unset, str]):
            update_date (Union[Unset, datetime.datetime]):
            external_account_id (Union[None, Unset, str]):
     """

    environment_id: Union[None, str]
    structure_code: Union[None, str]
    account_code: Union[None, str]
    account_description: Union[None, str]
    currency_code: Union[None, str]
    company_code: Union[None, str]
    account_key: Union[None, str]
    original_account_code: Union[None, str]
    account_number: Union[None, str]
    account_type_description: Union[None, str]
    account_category: Union[None, str]
    account_id: Union[Unset, int] = UNSET
    account_type: Union[Unset, int] = UNSET
    account_status: Union[Unset, int] = UNSET
    debit_credit_type: Union[Unset, int] = UNSET
    reference01: Union[None, Unset, str] = UNSET
    reference02: Union[None, Unset, str] = UNSET
    reference03: Union[None, Unset, str] = UNSET
    update_date: Union[Unset, datetime.datetime] = UNSET
    external_account_id: Union[None, Unset, str] = UNSET





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, str]
        environment_id = self.environment_id

        structure_code: Union[None, str]
        structure_code = self.structure_code

        account_code: Union[None, str]
        account_code = self.account_code

        account_description: Union[None, str]
        account_description = self.account_description

        currency_code: Union[None, str]
        currency_code = self.currency_code

        company_code: Union[None, str]
        company_code = self.company_code

        account_key: Union[None, str]
        account_key = self.account_key

        original_account_code: Union[None, str]
        original_account_code = self.original_account_code

        account_number: Union[None, str]
        account_number = self.account_number

        account_type_description: Union[None, str]
        account_type_description = self.account_type_description

        account_category: Union[None, str]
        account_category = self.account_category

        account_id = self.account_id

        account_type = self.account_type

        account_status = self.account_status

        debit_credit_type = self.debit_credit_type

        reference01: Union[None, Unset, str]
        if isinstance(self.reference01, Unset):
            reference01 = UNSET
        else:
            reference01 = self.reference01

        reference02: Union[None, Unset, str]
        if isinstance(self.reference02, Unset):
            reference02 = UNSET
        else:
            reference02 = self.reference02

        reference03: Union[None, Unset, str]
        if isinstance(self.reference03, Unset):
            reference03 = UNSET
        else:
            reference03 = self.reference03

        update_date: Union[Unset, str] = UNSET
        if not isinstance(self.update_date, Unset):
            update_date = self.update_date.isoformat()

        external_account_id: Union[None, Unset, str]
        if isinstance(self.external_account_id, Unset):
            external_account_id = UNSET
        else:
            external_account_id = self.external_account_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "environmentId": environment_id,
            "structureCode": structure_code,
            "accountCode": account_code,
            "accountDescription": account_description,
            "currencyCode": currency_code,
            "companyCode": company_code,
            "accountKey": account_key,
            "originalAccountCode": original_account_code,
            "accountNumber": account_number,
            "accountTypeDescription": account_type_description,
            "accountCategory": account_category,
        })
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if account_status is not UNSET:
            field_dict["accountStatus"] = account_status
        if debit_credit_type is not UNSET:
            field_dict["debitCreditType"] = debit_credit_type
        if reference01 is not UNSET:
            field_dict["reference01"] = reference01
        if reference02 is not UNSET:
            field_dict["reference02"] = reference02
        if reference03 is not UNSET:
            field_dict["reference03"] = reference03
        if update_date is not UNSET:
            field_dict["updateDate"] = update_date
        if external_account_id is not UNSET:
            field_dict["externalAccountId"] = external_account_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_environment_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_id = _parse_environment_id(d.pop("environmentId"))


        def _parse_structure_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        structure_code = _parse_structure_code(d.pop("structureCode"))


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


        def _parse_currency_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        currency_code = _parse_currency_code(d.pop("currencyCode"))


        def _parse_company_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        company_code = _parse_company_code(d.pop("companyCode"))


        def _parse_account_key(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_key = _parse_account_key(d.pop("accountKey"))


        def _parse_original_account_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        original_account_code = _parse_original_account_code(d.pop("originalAccountCode"))


        def _parse_account_number(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_number = _parse_account_number(d.pop("accountNumber"))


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


        account_id = d.pop("accountId", UNSET)

        account_type = d.pop("accountType", UNSET)

        account_status = d.pop("accountStatus", UNSET)

        debit_credit_type = d.pop("debitCreditType", UNSET)

        def _parse_reference01(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        reference01 = _parse_reference01(d.pop("reference01", UNSET))


        def _parse_reference02(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        reference02 = _parse_reference02(d.pop("reference02", UNSET))


        def _parse_reference03(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        reference03 = _parse_reference03(d.pop("reference03", UNSET))


        _update_date = d.pop("updateDate", UNSET)
        update_date: Union[Unset, datetime.datetime]
        if isinstance(_update_date,  Unset):
            update_date = UNSET
        else:
            update_date = isoparse(_update_date)




        def _parse_external_account_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        external_account_id = _parse_external_account_id(d.pop("externalAccountId", UNSET))


        full_account = cls(
            environment_id=environment_id,
            structure_code=structure_code,
            account_code=account_code,
            account_description=account_description,
            currency_code=currency_code,
            company_code=company_code,
            account_key=account_key,
            original_account_code=original_account_code,
            account_number=account_number,
            account_type_description=account_type_description,
            account_category=account_category,
            account_id=account_id,
            account_type=account_type,
            account_status=account_status,
            debit_credit_type=debit_credit_type,
            reference01=reference01,
            reference02=reference02,
            reference03=reference03,
            update_date=update_date,
            external_account_id=external_account_id,
        )

        return full_account

