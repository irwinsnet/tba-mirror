"""General library classes and functions."""
import json
import pathlib
from typing import Any, Optional

import requests


class MirrorError(Exception):
    """Blue Mirror error."""


class Mirror:
    """Create a local mirror of Blue Alliance's dataset."""

    path: pathlib.Path
    """Path to mirror's root folder."""
    _tba_key: Optional[str]
    """Blue Alliance API authorization key."""

    def __init__(self, path: pathlib.Path, tba_key: Optional[str] = None) -> None:
        """Set path to mirror."""
        self.path = path
        self._tba_key = tba_key


    def _get_from_tba(self, endurl: str) -> dict[Any] | list[Any]:
        """Download data from The Blue Alliance read API."""
        if self._tba_key is None:
            raise MirrorError("No TBA key provided.")
        headers = {"X-TBA-Auth-Key": self._tba_key, "User-Agent": "bluemirror"}
        url = f"https://www.thebluealliance.com/api/v3/{endurl}"
        req = requests.get(url, headers=headers)
        return req.json()
    
    def route_to_path(self, route: str) -> pathlib.Path:
        """Convert a TBA route to a filesystem path."""
        return self.path / pathlib.Path(route).with_suffix(".json")
    
    def is_downloaded(self, endurl: str) -> bool:
        """Return True if endurl has already been downloaded to local mirror."""
        return self.route_to_path(endurl).exists()
    
    def retrieve(self, endurl: str) -> dict[Any] | list[Any] | None:
        """Retrieve data from local mirror or return None."""
        path = self.route_to_path(endurl)
        if path.exists():
            with open(path, "rt") as mfile:
                return json.load(mfile)
    
    def get(
        self,
        endurl: str,
        force_download: bool = False,
        verify_download: bool = True
    ) -> dict[Any] | list[Any] | None:
        """Retrieve TBA data from local mirror if available, or download."""
        if not force_download:
            data = self.retrieve(endurl)
            if data is not None:
                return data
        if verify_download:
            try:
                input(
                    "Data not in cache. Hit any key then ENTER to download from TBA, "
                    "Or just press ENTER to skip download. "
                )
            except EOFError:
                return None
        path = self.route_to_path(endurl)
        tba_data = self._get_from_tba(endurl)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "wt", ) as mfile:
            json.dump(tba_data, mfile, indent=2)
        return tba_data






    

