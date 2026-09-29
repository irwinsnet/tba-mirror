"""General library classes and functions."""
import json
import pathlib
from typing import Any, Optional

import requests


class MirrorError(Exception):
    """Blue Mirror error."""


class Mirror:
    """Create a local mirror of the Blue Alliance's dataset."""

    path: pathlib.Path
    """Path to mirror's root folder."""
    _tba_key: Optional[str]
    """Blue Alliance API authorization key."""

    def __init__(self, path: pathlib.Path, tba_key: Optional[str] = None) -> None:
        """Create or connect to a TBA Mirror for caching TBA Read API results.
        
        Use this method to create a new empty mirror, or to connect to an
        existing mirror.

        Args:
            path: The filesystem path to the mirror folder.
            tba_key: Your TBA Authorization key.
        """
        if not path.is_absolute():
            path = (pathlib.Path.cwd() / path).resolve()
        if not path.exists():
            path.mkdir(parents=True)
        if path.is_file():
            raise ValueError("Path must point to a folder, not a file.")
        self.path = path
        self._tba_key = tba_key
        print(f"Initialized mirror at {self.path}")


    def _get_from_tba(self, endurl: str) -> dict[Any] | list[Any]:
        """Download data from The Blue Alliance read API."""
        if self._tba_key is None:
            raise MirrorError("No TBA key provided.")
        headers = {"X-TBA-Auth-Key": self._tba_key, "User-Agent": "bluemirror"}
        url = f"https://www.thebluealliance.com/api/v3/{endurl}"
        req = requests.get(url, headers=headers)
        return req.json()
    
    def _route_to_path(self, route: str) -> pathlib.Path:
        """Convert a TBA route to a filesystem path."""
        return self.path / pathlib.Path(route).with_suffix(".json")
    
    def _is_downloaded(self, endurl: str) -> bool:
        """Return True if endurl has already been downloaded to local mirror."""
        return self._route_to_path(endurl).exists()
    
    def _retrieve(self, endurl: str) -> dict[Any] | list[Any] | None:
        """Retrieve data from local mirror or return None."""
        path = self._route_to_path(endurl)
        if path.exists():
            with open(path, "rt") as mfile:
                return json.load(mfile)
    
    def get(
        self,
        endpoint: str,
        force_download: bool = False,
        verify_download: bool = False
    ) -> dict[Any] | list[Any] | None:
        """Retrieve TBA data from the local mirror or from the TBA API.
        
        Args:
            endpoint: The endpoint formatted per the TBA Read API docs at
                https://www.thebluealliance.com/apidocs/v3. The forward slash at
                the start of the endpoint is optional.
            force_download: Redownload from the TBA API if True, even if the
                data has already been downloaded. Defaults to False.
            verify_download: Ask before downloading from TBA if True. Defaults
                to False.
        
        Returns:
            A dictionary or list. Uses Python's json library to convert the
            TBA text to Python data structures.
        """
        if not force_download:
            data = self._retrieve(endpoint)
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
        if endpoint.startswith("/"):
            endpoint = endpoint[1:]
        path = self._route_to_path(endpoint)
        tba_data = self._get_from_tba(endpoint)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "wt", ) as mfile:
            json.dump(tba_data, mfile, indent=2)
        return tba_data






    

