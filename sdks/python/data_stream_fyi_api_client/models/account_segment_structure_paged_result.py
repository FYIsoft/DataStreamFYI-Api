from collections.abc import Mapping
from typing import Any, TypeVar, Optional, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from typing import cast, Union
from typing import Union

if TYPE_CHECKING:
  from ..models.account_segment_structure import AccountSegmentStructure





T = TypeVar("T", bound="AccountSegmentStructurePagedResult")



@_attrs_define
class AccountSegmentStructurePagedResult:
    """ 
        Attributes:
            items (Union[None, Unset, list['AccountSegmentStructure']]):
            page_number (Union[Unset, int]):
            page_size (Union[Unset, int]):
            total_count (Union[Unset, int]):
            total_pages (Union[Unset, int]):
            has_previous_page (Union[Unset, bool]):
            has_next_page (Union[Unset, bool]):
     """

    items: Union[None, Unset, list['AccountSegmentStructure']] = UNSET
    page_number: Union[Unset, int] = UNSET
    page_size: Union[Unset, int] = UNSET
    total_count: Union[Unset, int] = UNSET
    total_pages: Union[Unset, int] = UNSET
    has_previous_page: Union[Unset, bool] = UNSET
    has_next_page: Union[Unset, bool] = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.account_segment_structure import AccountSegmentStructure
        items: Union[None, Unset, list[dict[str, Any]]]
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        page_number = self.page_number

        page_size = self.page_size

        total_count = self.total_count

        total_pages = self.total_pages

        has_previous_page = self.has_previous_page

        has_next_page = self.has_next_page


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if items is not UNSET:
            field_dict["items"] = items
        if page_number is not UNSET:
            field_dict["pageNumber"] = page_number
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if total_pages is not UNSET:
            field_dict["totalPages"] = total_pages
        if has_previous_page is not UNSET:
            field_dict["hasPreviousPage"] = has_previous_page
        if has_next_page is not UNSET:
            field_dict["hasNextPage"] = has_next_page

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_segment_structure import AccountSegmentStructure
        d = dict(src_dict)
        def _parse_items(data: object) -> Union[None, Unset, list['AccountSegmentStructure']]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = AccountSegmentStructure.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except: # noqa: E722
                pass
            return cast(Union[None, Unset, list['AccountSegmentStructure']], data)

        items = _parse_items(d.pop("items", UNSET))


        page_number = d.pop("pageNumber", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total_count = d.pop("totalCount", UNSET)

        total_pages = d.pop("totalPages", UNSET)

        has_previous_page = d.pop("hasPreviousPage", UNSET)

        has_next_page = d.pop("hasNextPage", UNSET)

        account_segment_structure_paged_result = cls(
            items=items,
            page_number=page_number,
            page_size=page_size,
            total_count=total_count,
            total_pages=total_pages,
            has_previous_page=has_previous_page,
            has_next_page=has_next_page,
        )

        return account_segment_structure_paged_result

