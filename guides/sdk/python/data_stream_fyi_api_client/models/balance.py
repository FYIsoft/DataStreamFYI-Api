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






T = TypeVar("T", bound="Balance")



@_attrs_define
class Balance:
    """ 
        Attributes:
            environment_id (Union[None, Unset, str]):
            book_code (Union[None, Unset, str]):
            full_gl_account (Union[None, Unset, str]):
            company_code (Union[None, Unset, str]):
            gl_account (Union[None, Unset, str]):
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
            amount (Union[None, Unset, float]):
            amount_with_sign (Union[None, Unset, float]):
            gl_effective_date (Union[None, Unset, datetime.datetime]):
            journal_number (Union[None, Unset, str]):
            journal_description (Union[None, Unset, str]):
            line_number (Union[None, Unset, int]):
            line_description (Union[None, Unset, str]):
            quantity (Union[None, Unset, float]):
            currency_code (Union[None, Unset, str]):
            journal_code (Union[None, Unset, str]):
            reference01 (Union[None, Unset, str]):
            reference02 (Union[None, Unset, str]):
            reference03 (Union[None, Unset, str]):
            account_type (Union[None, Unset, int]):
            calendar_id (Union[None, Unset, int]):
            calendar_code (Union[None, Unset, str]):
            period_year (Union[None, Unset, int]):
            period_number (Union[None, Unset, int]):
            period_quarter (Union[None, Unset, int]):
            account_type_description (Union[None, Unset, str]):
            account_category (Union[None, Unset, str]):
     """

    environment_id: Union[None, Unset, str] = UNSET
    book_code: Union[None, Unset, str] = UNSET
    full_gl_account: Union[None, Unset, str] = UNSET
    company_code: Union[None, Unset, str] = UNSET
    gl_account: Union[None, Unset, str] = UNSET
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
    amount: Union[None, Unset, float] = UNSET
    amount_with_sign: Union[None, Unset, float] = UNSET
    gl_effective_date: Union[None, Unset, datetime.datetime] = UNSET
    journal_number: Union[None, Unset, str] = UNSET
    journal_description: Union[None, Unset, str] = UNSET
    line_number: Union[None, Unset, int] = UNSET
    line_description: Union[None, Unset, str] = UNSET
    quantity: Union[None, Unset, float] = UNSET
    currency_code: Union[None, Unset, str] = UNSET
    journal_code: Union[None, Unset, str] = UNSET
    reference01: Union[None, Unset, str] = UNSET
    reference02: Union[None, Unset, str] = UNSET
    reference03: Union[None, Unset, str] = UNSET
    account_type: Union[None, Unset, int] = UNSET
    calendar_id: Union[None, Unset, int] = UNSET
    calendar_code: Union[None, Unset, str] = UNSET
    period_year: Union[None, Unset, int] = UNSET
    period_number: Union[None, Unset, int] = UNSET
    period_quarter: Union[None, Unset, int] = UNSET
    account_type_description: Union[None, Unset, str] = UNSET
    account_category: Union[None, Unset, str] = UNSET





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, Unset, str]
        if isinstance(self.environment_id, Unset):
            environment_id = UNSET
        else:
            environment_id = self.environment_id

        book_code: Union[None, Unset, str]
        if isinstance(self.book_code, Unset):
            book_code = UNSET
        else:
            book_code = self.book_code

        full_gl_account: Union[None, Unset, str]
        if isinstance(self.full_gl_account, Unset):
            full_gl_account = UNSET
        else:
            full_gl_account = self.full_gl_account

        company_code: Union[None, Unset, str]
        if isinstance(self.company_code, Unset):
            company_code = UNSET
        else:
            company_code = self.company_code

        gl_account: Union[None, Unset, str]
        if isinstance(self.gl_account, Unset):
            gl_account = UNSET
        else:
            gl_account = self.gl_account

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

        amount: Union[None, Unset, float]
        if isinstance(self.amount, Unset):
            amount = UNSET
        else:
            amount = self.amount

        amount_with_sign: Union[None, Unset, float]
        if isinstance(self.amount_with_sign, Unset):
            amount_with_sign = UNSET
        else:
            amount_with_sign = self.amount_with_sign

        gl_effective_date: Union[None, Unset, str]
        if isinstance(self.gl_effective_date, Unset):
            gl_effective_date = UNSET
        elif isinstance(self.gl_effective_date, datetime.datetime):
            gl_effective_date = self.gl_effective_date.isoformat()
        else:
            gl_effective_date = self.gl_effective_date

        journal_number: Union[None, Unset, str]
        if isinstance(self.journal_number, Unset):
            journal_number = UNSET
        else:
            journal_number = self.journal_number

        journal_description: Union[None, Unset, str]
        if isinstance(self.journal_description, Unset):
            journal_description = UNSET
        else:
            journal_description = self.journal_description

        line_number: Union[None, Unset, int]
        if isinstance(self.line_number, Unset):
            line_number = UNSET
        else:
            line_number = self.line_number

        line_description: Union[None, Unset, str]
        if isinstance(self.line_description, Unset):
            line_description = UNSET
        else:
            line_description = self.line_description

        quantity: Union[None, Unset, float]
        if isinstance(self.quantity, Unset):
            quantity = UNSET
        else:
            quantity = self.quantity

        currency_code: Union[None, Unset, str]
        if isinstance(self.currency_code, Unset):
            currency_code = UNSET
        else:
            currency_code = self.currency_code

        journal_code: Union[None, Unset, str]
        if isinstance(self.journal_code, Unset):
            journal_code = UNSET
        else:
            journal_code = self.journal_code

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

        account_type: Union[None, Unset, int]
        if isinstance(self.account_type, Unset):
            account_type = UNSET
        else:
            account_type = self.account_type

        calendar_id: Union[None, Unset, int]
        if isinstance(self.calendar_id, Unset):
            calendar_id = UNSET
        else:
            calendar_id = self.calendar_id

        calendar_code: Union[None, Unset, str]
        if isinstance(self.calendar_code, Unset):
            calendar_code = UNSET
        else:
            calendar_code = self.calendar_code

        period_year: Union[None, Unset, int]
        if isinstance(self.period_year, Unset):
            period_year = UNSET
        else:
            period_year = self.period_year

        period_number: Union[None, Unset, int]
        if isinstance(self.period_number, Unset):
            period_number = UNSET
        else:
            period_number = self.period_number

        period_quarter: Union[None, Unset, int]
        if isinstance(self.period_quarter, Unset):
            period_quarter = UNSET
        else:
            period_quarter = self.period_quarter

        account_type_description: Union[None, Unset, str]
        if isinstance(self.account_type_description, Unset):
            account_type_description = UNSET
        else:
            account_type_description = self.account_type_description

        account_category: Union[None, Unset, str]
        if isinstance(self.account_category, Unset):
            account_category = UNSET
        else:
            account_category = self.account_category


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if book_code is not UNSET:
            field_dict["bookCode"] = book_code
        if full_gl_account is not UNSET:
            field_dict["fullGlAccount"] = full_gl_account
        if company_code is not UNSET:
            field_dict["companyCode"] = company_code
        if gl_account is not UNSET:
            field_dict["glAccount"] = gl_account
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
        if amount is not UNSET:
            field_dict["amount"] = amount
        if amount_with_sign is not UNSET:
            field_dict["amountWithSign"] = amount_with_sign
        if gl_effective_date is not UNSET:
            field_dict["glEffectiveDate"] = gl_effective_date
        if journal_number is not UNSET:
            field_dict["journalNumber"] = journal_number
        if journal_description is not UNSET:
            field_dict["journalDescription"] = journal_description
        if line_number is not UNSET:
            field_dict["lineNumber"] = line_number
        if line_description is not UNSET:
            field_dict["lineDescription"] = line_description
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if currency_code is not UNSET:
            field_dict["currencyCode"] = currency_code
        if journal_code is not UNSET:
            field_dict["journalCode"] = journal_code
        if reference01 is not UNSET:
            field_dict["reference01"] = reference01
        if reference02 is not UNSET:
            field_dict["reference02"] = reference02
        if reference03 is not UNSET:
            field_dict["reference03"] = reference03
        if account_type is not UNSET:
            field_dict["accountType"] = account_type
        if calendar_id is not UNSET:
            field_dict["calendarId"] = calendar_id
        if calendar_code is not UNSET:
            field_dict["calendarCode"] = calendar_code
        if period_year is not UNSET:
            field_dict["periodYear"] = period_year
        if period_number is not UNSET:
            field_dict["periodNumber"] = period_number
        if period_quarter is not UNSET:
            field_dict["periodQuarter"] = period_quarter
        if account_type_description is not UNSET:
            field_dict["accountTypeDescription"] = account_type_description
        if account_category is not UNSET:
            field_dict["accountCategory"] = account_category

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_environment_id(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        environment_id = _parse_environment_id(d.pop("environmentId", UNSET))


        def _parse_book_code(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        book_code = _parse_book_code(d.pop("bookCode", UNSET))


        def _parse_full_gl_account(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        full_gl_account = _parse_full_gl_account(d.pop("fullGlAccount", UNSET))


        def _parse_company_code(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        company_code = _parse_company_code(d.pop("companyCode", UNSET))


        def _parse_gl_account(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        gl_account = _parse_gl_account(d.pop("glAccount", UNSET))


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


        def _parse_amount(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        amount = _parse_amount(d.pop("amount", UNSET))


        def _parse_amount_with_sign(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        amount_with_sign = _parse_amount_with_sign(d.pop("amountWithSign", UNSET))


        def _parse_gl_effective_date(data: object) -> Union[None, Unset, datetime.datetime]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                gl_effective_date_type_0 = isoparse(data)



                return gl_effective_date_type_0
            except: # noqa: E722
                pass
            return cast(Union[None, Unset, datetime.datetime], data)

        gl_effective_date = _parse_gl_effective_date(d.pop("glEffectiveDate", UNSET))


        def _parse_journal_number(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        journal_number = _parse_journal_number(d.pop("journalNumber", UNSET))


        def _parse_journal_description(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        journal_description = _parse_journal_description(d.pop("journalDescription", UNSET))


        def _parse_line_number(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        line_number = _parse_line_number(d.pop("lineNumber", UNSET))


        def _parse_line_description(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        line_description = _parse_line_description(d.pop("lineDescription", UNSET))


        def _parse_quantity(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        quantity = _parse_quantity(d.pop("quantity", UNSET))


        def _parse_currency_code(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        currency_code = _parse_currency_code(d.pop("currencyCode", UNSET))


        def _parse_journal_code(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        journal_code = _parse_journal_code(d.pop("journalCode", UNSET))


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


        def _parse_account_type(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        account_type = _parse_account_type(d.pop("accountType", UNSET))


        def _parse_calendar_id(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        calendar_id = _parse_calendar_id(d.pop("calendarId", UNSET))


        def _parse_calendar_code(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        calendar_code = _parse_calendar_code(d.pop("calendarCode", UNSET))


        def _parse_period_year(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        period_year = _parse_period_year(d.pop("periodYear", UNSET))


        def _parse_period_number(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        period_number = _parse_period_number(d.pop("periodNumber", UNSET))


        def _parse_period_quarter(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        period_quarter = _parse_period_quarter(d.pop("periodQuarter", UNSET))


        def _parse_account_type_description(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        account_type_description = _parse_account_type_description(d.pop("accountTypeDescription", UNSET))


        def _parse_account_category(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        account_category = _parse_account_category(d.pop("accountCategory", UNSET))


        balance = cls(
            environment_id=environment_id,
            book_code=book_code,
            full_gl_account=full_gl_account,
            company_code=company_code,
            gl_account=gl_account,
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
            amount=amount,
            amount_with_sign=amount_with_sign,
            gl_effective_date=gl_effective_date,
            journal_number=journal_number,
            journal_description=journal_description,
            line_number=line_number,
            line_description=line_description,
            quantity=quantity,
            currency_code=currency_code,
            journal_code=journal_code,
            reference01=reference01,
            reference02=reference02,
            reference03=reference03,
            account_type=account_type,
            calendar_id=calendar_id,
            calendar_code=calendar_code,
            period_year=period_year,
            period_number=period_number,
            period_quarter=period_quarter,
            account_type_description=account_type_description,
            account_category=account_category,
        )

        return balance

