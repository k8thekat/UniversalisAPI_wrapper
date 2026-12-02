# noqa: D100
# pyright: reportUnusedImport=false
from __future__ import annotations

import datetime
import json
import logging
from pathlib import Path
from time import time
from typing import TYPE_CHECKING, Optional

from neko_devkit import Launcher, build_parser, run_launcher, write_data_to_file

from async_universalis import CurrentData, DataCenter, HistoryData, HistoryDataEntries, ItemQuality, MultiPart, UniversalisAPI, World

if TYPE_CHECKING:
    from async_universalis import DataTypedAliase, MultiPartData


LOCAL_DATA_PATH: Path = Path.cwd().joinpath(".local_data")
RESPONSE_PATH: Path = Path.cwd().joinpath("_responses")
LOGGER: logging.Logger = logging.getLogger(__name__)
TIMESTAMP_FORMAT = "%d/%m | %H:%M(%Z)"


# Umbra: DC = Chaos
async def local_test() -> None:
    stime = time()
    # item_id = 10373 # magitek repair materials
    # await marketboard_parse(DataCenter.Chaos)
    async with UniversalisAPI() as market:
        parse_items(market, world_or_dc=DataCenter.Chaos, stack_size=2)
        await market.get_current_data("10373")
    LOGGER.info("Completed local_test() in %s seconds...", format(time() - stime, ".3f"))


async def dev_test() -> None:
    pass


async def marketboard_parse(world_or_dc: DataCenter | World) -> None:
    path = LOCAL_DATA_PATH.joinpath("marketboard_hunt")
    async with UniversalisAPI() as market:
        items: list[int] = await market.get_marketable_items()
        # print(len(items))
        for indx in range(0, len(items) - 1, 100):
            r_indx = indx + 100
            try:
                res: HistoryData | MultiPart | None = await market.get_bulk_history_data(
                    items[indx:r_indx], world_or_dc, num_listings=500, history=datetime.timedelta(days=14).total_seconds()
                )
            except Exception as e:  # noqa: BLE001 # A page that fails is skipped whatever the cause, the hunt keeps going.
                res = None
                LOGGER.error("Exception -> | Type: %s | Exc: %s", type(e), e)

            if res is None:
                LOGGER.warning("Failure to parse %s - %s of items", indx, r_indx)
                continue

            write_data_to_file(file_name=f"items_{indx}-{r_indx}{world_or_dc.name}.json", data=res.to_json(), path=path)
            LOGGER.info("Parsed %s -> %s items", indx, r_indx)


def parse_items(
    self: UniversalisAPI, world_or_dc: World | DataCenter, low_ppu: int = 500, low_velocity: int = 10, stack_size: int = 1
) -> None:
    path = LOCAL_DATA_PATH.joinpath("marketboard_hunt", world_or_dc.name)
    if path.exists() is False:
        LOGGER.error(
            "<%s.%s> | Failed to find a path related to the world_or_dc. | World or DC: %s | Path: %s",
            "local",
            "parse_items",
            world_or_dc,
            path,
        )
        return
    files = sorted(path.iterdir())
    universalis = self
    data: Optional[MultiPart] = None
    for file in files:
        # print(file)
        res: MultiPartData = json.load(file.open())
        if data is None:
            data = MultiPart(
                universalis=universalis,
                resolved_items=[
                    HistoryData(universalis=universalis, data=value) for value in res.get("items").values() if "entries" in value
                ],
                **res,
            )
        else:
            data.items.extend(
                [HistoryData(universalis=universalis, data=value) for value in res.get("items").values() if "entries" in value]
            )
            data.item_ids.extend(res.get("itemIDs"))
            data.unresolved_items.extend(res["unresolvedItems"])

    if data is None:
        LOGGER.error("Data Items is None")
        return
    results: list[str] = []
    # Sort our items by sale velocity, then look at the price per unit/stack size.
    for item in sorted(data.items, key=lambda x: x.regular_sale_velocity, reverse=True):
        if item.regular_sale_velocity > 0 and isinstance(item, HistoryData):
            try:
                entry: HistoryDataEntries = item.entries[0]
                # and item.regular_sale_velocity < entry.quantity
                if entry.quantity >= stack_size and item.regular_sale_velocity >= low_velocity and entry.price_per_unit >= low_ppu:
                    LOGGER.info("Item Name: %s [%s]", item.name, item.item_id)
                    LOGGER.info("Sale Velocity: %s", item.regular_sale_velocity)
                    LOGGER.info("PPU: %s | Stack Size Sold: %s", entry.price_per_unit, entry.quantity)
                    results.append(
                        f"Item: {item.name}[{item.item_id}] || Sale Velocity: {item.regular_sale_velocity} || "
                        f"PPU: {entry.price_per_unit} || Stack Size: {entry.quantity}"
                    )
            except IndexError:
                continue
    write_data_to_file(file_name=f"{world_or_dc.name}_results.md", data=results, path=LOCAL_DATA_PATH)


if __name__ == "__main__":
    # Logging section.
    LOGGER.name = "Local Logging - "
    _parsed_args: Launcher = build_parser().parse_known_args(namespace=Launcher())[0]
    run_launcher(_parsed_args, local=local_test, build=dev_test)
