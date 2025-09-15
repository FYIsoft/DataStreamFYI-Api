from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union






T = TypeVar("T", bound="ReportRollUp")



@_attrs_define
class ReportRollUp:
    """ 
        Attributes:
            account_number (Union[None, str]):
            account_description (Union[None, str]):
            gl_row (Union[None, str]):
            row_definition_id (Union[Unset, int]):
            environment_id (Union[Unset, int]):
            data_source_id (Union[Unset, int]):
            level_1_name (Union[None, Unset, str]):
            level_1_order (Union[None, Unset, int]):
            level_2_name (Union[None, Unset, str]):
            level_2_order (Union[None, Unset, int]):
            level_3_name (Union[None, Unset, str]):
            level_3_order (Union[None, Unset, int]):
            level_4_name (Union[None, Unset, str]):
            level_4_order (Union[None, Unset, int]):
            level_5_name (Union[None, Unset, str]):
            level_5_order (Union[None, Unset, int]):
            level_6_name (Union[None, Unset, str]):
            level_6_order (Union[None, Unset, int]):
            level_7_name (Union[None, Unset, str]):
            level_7_order (Union[None, Unset, int]):
            level_8_name (Union[None, Unset, str]):
            level_8_order (Union[None, Unset, int]):
            level_9_name (Union[None, Unset, str]):
            level_9_order (Union[None, Unset, int]):
            level_10_name (Union[None, Unset, str]):
            level_10_order (Union[None, Unset, int]):
            level_11_name (Union[None, Unset, str]):
            level_11_order (Union[None, Unset, int]):
            level_12_name (Union[None, Unset, str]):
            level_12_order (Union[None, Unset, int]):
     """

    account_number: Union[None, str]
    account_description: Union[None, str]
    gl_row: Union[None, str]
    row_definition_id: Union[Unset, int] = UNSET
    environment_id: Union[Unset, int] = UNSET
    data_source_id: Union[Unset, int] = UNSET
    level_1_name: Union[None, Unset, str] = UNSET
    level_1_order: Union[None, Unset, int] = UNSET
    level_2_name: Union[None, Unset, str] = UNSET
    level_2_order: Union[None, Unset, int] = UNSET
    level_3_name: Union[None, Unset, str] = UNSET
    level_3_order: Union[None, Unset, int] = UNSET
    level_4_name: Union[None, Unset, str] = UNSET
    level_4_order: Union[None, Unset, int] = UNSET
    level_5_name: Union[None, Unset, str] = UNSET
    level_5_order: Union[None, Unset, int] = UNSET
    level_6_name: Union[None, Unset, str] = UNSET
    level_6_order: Union[None, Unset, int] = UNSET
    level_7_name: Union[None, Unset, str] = UNSET
    level_7_order: Union[None, Unset, int] = UNSET
    level_8_name: Union[None, Unset, str] = UNSET
    level_8_order: Union[None, Unset, int] = UNSET
    level_9_name: Union[None, Unset, str] = UNSET
    level_9_order: Union[None, Unset, int] = UNSET
    level_10_name: Union[None, Unset, str] = UNSET
    level_10_order: Union[None, Unset, int] = UNSET
    level_11_name: Union[None, Unset, str] = UNSET
    level_11_order: Union[None, Unset, int] = UNSET
    level_12_name: Union[None, Unset, str] = UNSET
    level_12_order: Union[None, Unset, int] = UNSET





    def to_dict(self) -> dict[str, Any]:
        account_number: Union[None, str]
        account_number = self.account_number

        account_description: Union[None, str]
        account_description = self.account_description

        gl_row: Union[None, str]
        gl_row = self.gl_row

        row_definition_id = self.row_definition_id

        environment_id = self.environment_id

        data_source_id = self.data_source_id

        level_1_name: Union[None, Unset, str]
        if isinstance(self.level_1_name, Unset):
            level_1_name = UNSET
        else:
            level_1_name = self.level_1_name

        level_1_order: Union[None, Unset, int]
        if isinstance(self.level_1_order, Unset):
            level_1_order = UNSET
        else:
            level_1_order = self.level_1_order

        level_2_name: Union[None, Unset, str]
        if isinstance(self.level_2_name, Unset):
            level_2_name = UNSET
        else:
            level_2_name = self.level_2_name

        level_2_order: Union[None, Unset, int]
        if isinstance(self.level_2_order, Unset):
            level_2_order = UNSET
        else:
            level_2_order = self.level_2_order

        level_3_name: Union[None, Unset, str]
        if isinstance(self.level_3_name, Unset):
            level_3_name = UNSET
        else:
            level_3_name = self.level_3_name

        level_3_order: Union[None, Unset, int]
        if isinstance(self.level_3_order, Unset):
            level_3_order = UNSET
        else:
            level_3_order = self.level_3_order

        level_4_name: Union[None, Unset, str]
        if isinstance(self.level_4_name, Unset):
            level_4_name = UNSET
        else:
            level_4_name = self.level_4_name

        level_4_order: Union[None, Unset, int]
        if isinstance(self.level_4_order, Unset):
            level_4_order = UNSET
        else:
            level_4_order = self.level_4_order

        level_5_name: Union[None, Unset, str]
        if isinstance(self.level_5_name, Unset):
            level_5_name = UNSET
        else:
            level_5_name = self.level_5_name

        level_5_order: Union[None, Unset, int]
        if isinstance(self.level_5_order, Unset):
            level_5_order = UNSET
        else:
            level_5_order = self.level_5_order

        level_6_name: Union[None, Unset, str]
        if isinstance(self.level_6_name, Unset):
            level_6_name = UNSET
        else:
            level_6_name = self.level_6_name

        level_6_order: Union[None, Unset, int]
        if isinstance(self.level_6_order, Unset):
            level_6_order = UNSET
        else:
            level_6_order = self.level_6_order

        level_7_name: Union[None, Unset, str]
        if isinstance(self.level_7_name, Unset):
            level_7_name = UNSET
        else:
            level_7_name = self.level_7_name

        level_7_order: Union[None, Unset, int]
        if isinstance(self.level_7_order, Unset):
            level_7_order = UNSET
        else:
            level_7_order = self.level_7_order

        level_8_name: Union[None, Unset, str]
        if isinstance(self.level_8_name, Unset):
            level_8_name = UNSET
        else:
            level_8_name = self.level_8_name

        level_8_order: Union[None, Unset, int]
        if isinstance(self.level_8_order, Unset):
            level_8_order = UNSET
        else:
            level_8_order = self.level_8_order

        level_9_name: Union[None, Unset, str]
        if isinstance(self.level_9_name, Unset):
            level_9_name = UNSET
        else:
            level_9_name = self.level_9_name

        level_9_order: Union[None, Unset, int]
        if isinstance(self.level_9_order, Unset):
            level_9_order = UNSET
        else:
            level_9_order = self.level_9_order

        level_10_name: Union[None, Unset, str]
        if isinstance(self.level_10_name, Unset):
            level_10_name = UNSET
        else:
            level_10_name = self.level_10_name

        level_10_order: Union[None, Unset, int]
        if isinstance(self.level_10_order, Unset):
            level_10_order = UNSET
        else:
            level_10_order = self.level_10_order

        level_11_name: Union[None, Unset, str]
        if isinstance(self.level_11_name, Unset):
            level_11_name = UNSET
        else:
            level_11_name = self.level_11_name

        level_11_order: Union[None, Unset, int]
        if isinstance(self.level_11_order, Unset):
            level_11_order = UNSET
        else:
            level_11_order = self.level_11_order

        level_12_name: Union[None, Unset, str]
        if isinstance(self.level_12_name, Unset):
            level_12_name = UNSET
        else:
            level_12_name = self.level_12_name

        level_12_order: Union[None, Unset, int]
        if isinstance(self.level_12_order, Unset):
            level_12_order = UNSET
        else:
            level_12_order = self.level_12_order


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "accountNumber": account_number,
            "accountDescription": account_description,
            "glRow": gl_row,
        })
        if row_definition_id is not UNSET:
            field_dict["rowDefinitionID"] = row_definition_id
        if environment_id is not UNSET:
            field_dict["environmentId"] = environment_id
        if data_source_id is not UNSET:
            field_dict["dataSourceID"] = data_source_id
        if level_1_name is not UNSET:
            field_dict["level1_Name"] = level_1_name
        if level_1_order is not UNSET:
            field_dict["level1_Order"] = level_1_order
        if level_2_name is not UNSET:
            field_dict["level2_Name"] = level_2_name
        if level_2_order is not UNSET:
            field_dict["level2_Order"] = level_2_order
        if level_3_name is not UNSET:
            field_dict["level3_Name"] = level_3_name
        if level_3_order is not UNSET:
            field_dict["level3_Order"] = level_3_order
        if level_4_name is not UNSET:
            field_dict["level4_Name"] = level_4_name
        if level_4_order is not UNSET:
            field_dict["level4_Order"] = level_4_order
        if level_5_name is not UNSET:
            field_dict["level5_Name"] = level_5_name
        if level_5_order is not UNSET:
            field_dict["level5_Order"] = level_5_order
        if level_6_name is not UNSET:
            field_dict["level6_Name"] = level_6_name
        if level_6_order is not UNSET:
            field_dict["level6_Order"] = level_6_order
        if level_7_name is not UNSET:
            field_dict["level7_Name"] = level_7_name
        if level_7_order is not UNSET:
            field_dict["level7_Order"] = level_7_order
        if level_8_name is not UNSET:
            field_dict["level8_Name"] = level_8_name
        if level_8_order is not UNSET:
            field_dict["level8_Order"] = level_8_order
        if level_9_name is not UNSET:
            field_dict["level9_Name"] = level_9_name
        if level_9_order is not UNSET:
            field_dict["level9_Order"] = level_9_order
        if level_10_name is not UNSET:
            field_dict["level10_Name"] = level_10_name
        if level_10_order is not UNSET:
            field_dict["level10_Order"] = level_10_order
        if level_11_name is not UNSET:
            field_dict["level11_Name"] = level_11_name
        if level_11_order is not UNSET:
            field_dict["level11_Order"] = level_11_order
        if level_12_name is not UNSET:
            field_dict["level12_Name"] = level_12_name
        if level_12_order is not UNSET:
            field_dict["level12_Order"] = level_12_order

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_account_number(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_number = _parse_account_number(d.pop("accountNumber"))


        def _parse_account_description(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        account_description = _parse_account_description(d.pop("accountDescription"))


        def _parse_gl_row(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        gl_row = _parse_gl_row(d.pop("glRow"))


        row_definition_id = d.pop("rowDefinitionID", UNSET)

        environment_id = d.pop("environmentId", UNSET)

        data_source_id = d.pop("dataSourceID", UNSET)

        def _parse_level_1_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_1_name = _parse_level_1_name(d.pop("level1_Name", UNSET))


        def _parse_level_1_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_1_order = _parse_level_1_order(d.pop("level1_Order", UNSET))


        def _parse_level_2_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_2_name = _parse_level_2_name(d.pop("level2_Name", UNSET))


        def _parse_level_2_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_2_order = _parse_level_2_order(d.pop("level2_Order", UNSET))


        def _parse_level_3_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_3_name = _parse_level_3_name(d.pop("level3_Name", UNSET))


        def _parse_level_3_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_3_order = _parse_level_3_order(d.pop("level3_Order", UNSET))


        def _parse_level_4_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_4_name = _parse_level_4_name(d.pop("level4_Name", UNSET))


        def _parse_level_4_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_4_order = _parse_level_4_order(d.pop("level4_Order", UNSET))


        def _parse_level_5_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_5_name = _parse_level_5_name(d.pop("level5_Name", UNSET))


        def _parse_level_5_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_5_order = _parse_level_5_order(d.pop("level5_Order", UNSET))


        def _parse_level_6_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_6_name = _parse_level_6_name(d.pop("level6_Name", UNSET))


        def _parse_level_6_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_6_order = _parse_level_6_order(d.pop("level6_Order", UNSET))


        def _parse_level_7_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_7_name = _parse_level_7_name(d.pop("level7_Name", UNSET))


        def _parse_level_7_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_7_order = _parse_level_7_order(d.pop("level7_Order", UNSET))


        def _parse_level_8_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_8_name = _parse_level_8_name(d.pop("level8_Name", UNSET))


        def _parse_level_8_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_8_order = _parse_level_8_order(d.pop("level8_Order", UNSET))


        def _parse_level_9_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_9_name = _parse_level_9_name(d.pop("level9_Name", UNSET))


        def _parse_level_9_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_9_order = _parse_level_9_order(d.pop("level9_Order", UNSET))


        def _parse_level_10_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_10_name = _parse_level_10_name(d.pop("level10_Name", UNSET))


        def _parse_level_10_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_10_order = _parse_level_10_order(d.pop("level10_Order", UNSET))


        def _parse_level_11_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_11_name = _parse_level_11_name(d.pop("level11_Name", UNSET))


        def _parse_level_11_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_11_order = _parse_level_11_order(d.pop("level11_Order", UNSET))


        def _parse_level_12_name(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        level_12_name = _parse_level_12_name(d.pop("level12_Name", UNSET))


        def _parse_level_12_order(data: object) -> Union[None, Unset, int]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, int], data)

        level_12_order = _parse_level_12_order(d.pop("level12_Order", UNSET))


        report_roll_up = cls(
            account_number=account_number,
            account_description=account_description,
            gl_row=gl_row,
            row_definition_id=row_definition_id,
            environment_id=environment_id,
            data_source_id=data_source_id,
            level_1_name=level_1_name,
            level_1_order=level_1_order,
            level_2_name=level_2_name,
            level_2_order=level_2_order,
            level_3_name=level_3_name,
            level_3_order=level_3_order,
            level_4_name=level_4_name,
            level_4_order=level_4_order,
            level_5_name=level_5_name,
            level_5_order=level_5_order,
            level_6_name=level_6_name,
            level_6_order=level_6_order,
            level_7_name=level_7_name,
            level_7_order=level_7_order,
            level_8_name=level_8_name,
            level_8_order=level_8_order,
            level_9_name=level_9_name,
            level_9_order=level_9_order,
            level_10_name=level_10_name,
            level_10_order=level_10_order,
            level_11_name=level_11_name,
            level_11_order=level_11_order,
            level_12_name=level_12_name,
            level_12_order=level_12_order,
        )

        return report_roll_up

