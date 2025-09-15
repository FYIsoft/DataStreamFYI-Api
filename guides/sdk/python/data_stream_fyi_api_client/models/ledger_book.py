from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union






T = TypeVar("T", bound="LedgerBook")



@_attrs_define
class LedgerBook:
    """ 
        Attributes:
            environment_id (Union[None, str]):
            currency_code (Union[None, str]):
            book_code (Union[None, str]):
            currency_type_description (Union[None, str]):
            balance_type_description (Union[None, str]):
            book_id (Union[Unset, int]):
            currency_type (Union[Unset, int]):
            balance_type (Union[Unset, int]):
     """

    environment_id: Union[None, str]
    currency_code: Union[None, str]
    book_code: Union[None, str]
    currency_type_description: Union[None, str]
    balance_type_description: Union[None, str]
    book_id: Union[Unset, int] = UNSET
    currency_type: Union[Unset, int] = UNSET
    balance_type: Union[Unset, int] = UNSET





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, str]
        environment_id = self.environment_id

        currency_code: Union[None, str]
        currency_code = self.currency_code

        book_code: Union[None, str]
        book_code = self.book_code

        currency_type_description: Union[None, str]
        currency_type_description = self.currency_type_description

        balance_type_description: Union[None, str]
        balance_type_description = self.balance_type_description

        book_id = self.book_id

        currency_type = self.currency_type

        balance_type = self.balance_type


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "environmentId": environment_id,
            "currencyCode": currency_code,
            "bookCode": book_code,
            "currencyTypeDescription": currency_type_description,
            "balanceTypeDescription": balance_type_description,
        })
        if book_id is not UNSET:
            field_dict["bookId"] = book_id
        if currency_type is not UNSET:
            field_dict["currencyType"] = currency_type
        if balance_type is not UNSET:
            field_dict["balanceType"] = balance_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_environment_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_id = _parse_environment_id(d.pop("environmentId"))


        def _parse_currency_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        currency_code = _parse_currency_code(d.pop("currencyCode"))


        def _parse_book_code(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        book_code = _parse_book_code(d.pop("bookCode"))


        def _parse_currency_type_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        currency_type_description = _parse_currency_type_description(d.pop("currencyTypeDescription"))


        def _parse_balance_type_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        balance_type_description = _parse_balance_type_description(d.pop("balanceTypeDescription"))


        book_id = d.pop("bookId", UNSET)

        currency_type = d.pop("currencyType", UNSET)

        balance_type = d.pop("balanceType", UNSET)

        ledger_book = cls(
            environment_id=environment_id,
            currency_code=currency_code,
            book_code=book_code,
            currency_type_description=currency_type_description,
            balance_type_description=balance_type_description,
            book_id=book_id,
            currency_type=currency_type,
            balance_type=balance_type,
        )

        return ledger_book

