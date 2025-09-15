from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast, Union






T = TypeVar("T", bound="LedgerCompany")



@_attrs_define
class LedgerCompany:
    """ 
        Attributes:
            environment_id (Union[None, str]):
            company_code (Union[None, str]):
            structure_code (Union[None, str]):
            calendar_code (Union[None, str]):
            company_description (Union[None, str]):
            account_currency_rule (Union[None, str]):
            display_name (Union[None, str]):
     """

    environment_id: Union[None, str]
    company_code: Union[None, str]
    structure_code: Union[None, str]
    calendar_code: Union[None, str]
    company_description: Union[None, str]
    account_currency_rule: Union[None, str]
    display_name: Union[None, str]





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, str]
        environment_id = self.environment_id

        company_code: Union[None, str]
        company_code = self.company_code

        structure_code: Union[None, str]
        structure_code = self.structure_code

        calendar_code: Union[None, str]
        calendar_code = self.calendar_code

        company_description: Union[None, str]
        company_description = self.company_description

        account_currency_rule: Union[None, str]
        account_currency_rule = self.account_currency_rule

        display_name: Union[None, str]
        display_name = self.display_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "environmentId": environment_id,
            "companyCode": company_code,
            "structureCode": structure_code,
            "calendarCode": calendar_code,
            "companyDescription": company_description,
            "accountCurrencyRule": account_currency_rule,
            "displayName": display_name,
        })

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


        def _parse_structure_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        structure_code = _parse_structure_code(d.pop("structureCode"))


        def _parse_calendar_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        calendar_code = _parse_calendar_code(d.pop("calendarCode"))


        def _parse_company_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        company_description = _parse_company_description(d.pop("companyDescription"))


        def _parse_account_currency_rule(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_currency_rule = _parse_account_currency_rule(d.pop("accountCurrencyRule"))


        def _parse_display_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        display_name = _parse_display_name(d.pop("displayName"))


        ledger_company = cls(
            environment_id=environment_id,
            company_code=company_code,
            structure_code=structure_code,
            calendar_code=calendar_code,
            company_description=company_description,
            account_currency_rule=account_currency_rule,
            display_name=display_name,
        )

        return ledger_company

