from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast, Union
from typing import Union






T = TypeVar("T", bound="AccountSegmentStructure")



@_attrs_define
class AccountSegmentStructure:
    """ 
        Attributes:
            environment_id (Union[None, str]):
            name (Union[None, str]):
            element_category (Union[Unset, int]):
            length (Union[Unset, int]):
            order (Union[Unset, int]):
     """

    environment_id: Union[None, str]
    name: Union[None, str]
    element_category: Union[Unset, int] = UNSET
    length: Union[Unset, int] = UNSET
    order: Union[Unset, int] = UNSET





    def to_dict(self) -> dict[str, Any]:
        environment_id: Union[None, str]
        environment_id = self.environment_id

        name: Union[None, str]
        name = self.name

        element_category = self.element_category

        length = self.length

        order = self.order


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "environmentId": environment_id,
            "name": name,
        })
        if element_category is not UNSET:
            field_dict["elementCategory"] = element_category
        if length is not UNSET:
            field_dict["length"] = length
        if order is not UNSET:
            field_dict["order"] = order

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_environment_id(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        environment_id = _parse_environment_id(d.pop("environmentId"))


        def _parse_name(data: object) -> Union[None, str]:
            if data is None:
                return data
            return cast(Union[None, str], data)

        name = _parse_name(d.pop("name"))


        element_category = d.pop("elementCategory", UNSET)

        length = d.pop("length", UNSET)

        order = d.pop("order", UNSET)

        account_segment_structure = cls(
            environment_id=environment_id,
            name=name,
            element_category=element_category,
            length=length,
            order=order,
        )

        return account_segment_structure

