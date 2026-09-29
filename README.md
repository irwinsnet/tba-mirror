# TBA-Mirror
Stacy Irwin  
13 March 2026

Updated: 29 September 2026

TBA-Mirror is a Python package that helps you work with data from *The Blue Alliance*
Read API. Here are some of the things TBA-Mirror does:

1. Provides a *get* method that builds the an HTTP request that can
be submitted to *The Blue Alliance* (TBA).
2. Caches all data that you download from TBA. In other words, it
saves all TBA data to your file system.
3. Uses Python's json library to convert the data from TBA into nested
Python lists or dictionaries.
4. Every time you request data from TBA, TBA-Mirror checks if you already
downloaded it. TBA-Mirror gets the data from your local filesystem if it's
already been downloaded.

TBA-Mirror is great for when you are creating complex charts or data
aggregations from TBA data. Instead of re-downloading the data from the
internet every time you revise your data pipeline, TBA-Mirror just gets the data
from disk. This speeds up your application and reduces the load on the TBA
website.

Be careful if you are using TBA-Mirror for competitions that are in progress.
Data for in-progress events is continually updated throughout the competition.
TBA-Mirror won't check for updated data unless you specifically tell it to.

## TBA-Mirror QuickStart

### Step 1: Install TBA-Mirror
1. Create a virtual Python environment.
```bash
# Using uv (recommended)
uv venv

# Using Python
python -m venv .venv
```

2. Activate the environment.
```bash
# Windows
.venv\Scripts\activate

# Mac and Linux
source .venv/bin/activate
```

3. Download the TBA-Mirror wheel file from
https://github.com/irwinsnet/tba-mirror/blob/main/dist/tba_mirror-0.1.0-py3-none-any.whl.
The wheel file contains the entire TBA-Mirror Python package and instructions on
how to install its dependencies.

4. Install the wheel file into your environment. Adjust the file paths to
account for where you saved the wheel file on your computer.
```bash
# Using uv
uv pip install path/to/downloaded/tba_mirror-0.1.0-py3-none-any.whl

# Using pip
pip install path/to/downloaded/tba_mirror-0.1.0-py3-none-any.whl
```

### Step 2: Imports

Import the `tba_mirror` package.

```python
import tba_mirror
```

### Step 3: Authorization

You'll need to provide your own TBA _Read API_ authorization key. In this
example, we are storing the key as a string in a Python module named `auth.py`.
Be sure to add `auth.py` to your .gitignore file if you are using it within a
Git repo!

Here is an example auth.py file:

```python
# auth.py
tba_key = "11223344556677889900notarealkeyaabbccddee"
```

Once your `auth.py` file is created, you can bring your authorization key into
your Python namespace like this:

```python
import auth
tba_key = auth.tba_key
```

#### Getting a TBA API Key

It takes just a couple minutes to get an authorization key from TBA. Follow
these instructions if you don't already have an authorization key.

1. Go to https://www.thebluealliance.com/
2. Select *myTBA* from the menu.
3. Create an account and log in to _The Blue Alliance_.
4. Select *More* and then *Account* from the menu.
5. Scroll down to the *Read API Key* section.
6. Enter a name for your TBA key. It doesn't matter what the name is.
7. Press the green *Add New Key* button.
8. Copy your key and save it somewhere, like in your auth.py file.


### Step 4: Get a Path
Get a path to the folder where you'll store your mirror. That is, the folder
where you'll cache Blue Alliance data.

We recommend using the [pathlib](https://docs.python.org/3/library/pathlib.html)
package from the Python Standard Library to manage filesystem paths.

```python
# Create a path that points to the mirror subfolder within the current working
#   directory.
import pathlib
mirror_path = pathlib.Path.cwd() / "mirror"
```

## Step 5: Initialize the Mirror
Create a mirror object. We'll use the mirror object to get data from TBA. We need to pass the path to our mirror folder and our TBA authorization key to the initialization function.

```python
mirror = tba_mirror.Mirror(mirror_path, tba_key)
```

## Step 6: Get Data from TBA

```python
mirror.get("/districts/2026")
```
The `.get` method will produce the following output:
```python
[
  {
    "abbreviation": "ca",
    "display_name": "FIRST California",
    "key": "2026ca",
    "official_advancement_counts": {
      "cmp": 46,
      "dcmp": 120
    },
    "year": 2026
  },
  {
    "abbreviation": "fch",
    "display_name": "FIRST Chesapeake",
    "key": "2026fch",
    "official_advancement_counts": {
      "cmp": 19,
      "dcmp": 54
    },
    "year": 2026
  },
  ...
]
```
TBA-Mirror downloaded this data from the TBA website (assuming this is the first
time you've requested the `/districts/2026` endpoint). TBA-Mirror ALSO saved the
JSON data in a text file inside the *mirror* folder. If you were to call
`mirror.get("/districts/2026")` again, TBA-Mirror would skip the download and
retrieve the data from this file. You could force TAB-Mirror to re-download the
data by setting the `get` methods `force_download` argument to `True`.

## Understanding TBA Read API Endpoints

### Endpoints

The string that you pass to the `get` method is called an endpoint. The TBA
Read API has tons of endpoints that provide detailed information on FRC teams
and competitions. The full list of endpoints is available at
https://www.thebluealliance.com/apidocs/v3.

The endpoint that we called in the prior section is listed in the TBA
documentation as `/districts/{year}`. Curly braces indicate a parameter that
you provide. So when we provided `/districts/2026`, we got all the FRC
competition districts that were active in 2026.

FYI, the starting forward slash ('/') in the endpoint parameter to the `get`
method is optional.

### Keys

Take a look at the data returned by TBA in step 6 above. Each district has a
key value, such as "2026ca" or "2026fch". TBA uses keys to uniquely identify
districts, events, teams, matches, and more. Suppose we want a list of all
events for the *First Chesapeake* district. If we request the
`/district/2026fch/events/` endpoint (listed in the docs as
`/district/{district_key}/events`), we'll get this:

```python
[
    {
    "address": "4798 Mountain Road",
    "city": "Pasadena",
    "country": "USA",
    "district": {
        "abbreviation": "fch",
        "display_name": "FIRST Chesapeake",
        "key": "2026fch",
        "official_advancement_counts": {
        "cmp": 19,
        "dcmp": 54
        },
        "year": 2026
    },
    "division_keys": [],
    "end_date": "2026-03-15",
    "event_code": "mdpas",
    "event_type": 1,
    "event_type_string": "District",
    "first_event_code": "mdpas",
    "first_event_id": None,
    "gmaps_place_id": None,
    "gmaps_url": None,
    "key": "2026mdpas",
    "lat": None,
    "lng": None,
    "location_name": "Chesapeake High School",
    "name": "FCH District Pasadena MD Event presented by Plummer Industries",
    "parent_event_key": None,
    "playoff_type": 10,
    "playoff_type_string": "Double Elimination Bracket (8 Alliances)",
    "postal_code": "21122",
    "remap_teams": None,
    "short_name": "Pasadena MD",
    "start_date": "2026-03-13",
    "state_prov": "MD",
    "timezone": "America/New_York",
    "webcasts": [
        {
        "channel": "l2KbqI3ZNtk",
        "date": "2026-03-14",
        "type": "youtube"
        },
        {
        "channel": "nbLGo___f8E",
        "date": "2026-03-15",
        "type": "youtube"
        }
    ],
    "website": "https://www.firstchesapeake.org/",
    "week": 1,
    "year": 2026
    }
]
```

We could use the `/event/2026mdpas/matches` endpoint to get the detailed match
schedule and results for this competition.

Other useful endpoints:
* `/district/{district_key}/teams`
* `/event/{event_key}/teams`
* `/event/{event_key}/rankings`
* `/district/{district_key}/rankings`

## Converting Results to Dataframes
Some TBA results, like the district listing, are flat lists of Python
dictionaries. These are easily converted to Pandas or Polars dataframees by
passing them to the DataFrame class. Match results, on the other hand, are
highly nested. We recommend you use
[list comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions) and
[dictionary comprehensions](https://realpython.com/python-dictionary-comprehension/)
to convert flatten the results before you create a dataframe from them.

## 
## Reference

Theses method signatures and docstring will tell you waht you need to know.

### Creating a Mirror Object

```python
    def __init__(self, path: pathlib.Path, tba_key: Optional[str] = None) -> None:
        """Create or connect to a TBA Mirror for caching TBA Read API results.
        
        Use this method to create a new empty mirror, or to connect to an
        existing mirror.

        Args:
            path: The filesystem path to the mirror folder.
            tba_key: Your TBA Authorization key.
        """
```

### Requesting Data From TBA

```python 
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
```

## Mirror Structure

TBA-Mirror stores all data as JSON text files.
* Let's suppose you are green and
  about 900 years old. Then your user folder on Windows is probably
  `C:\Users\yoda`.
* You decide to put your mirror in your user folder at `C:\Users\yoda\mirror`.
* You want to get the match results for the PNW district's Bonney Lake
  competition that occurred during week 1 of 2026. The key for this competition
  is *2026wabon*. You call `mirror.get("/event/2026wabon/matches")`.
* The matche data is now stored at
  `C:\Users\yoda\mirror\event\2026wabon\matches.json`

Do you see that pattern? The filesystem path matches the endpoint. Every
segment of the endpoint (every bit between slashes) corresponds to a folder,
except for the last part of the endpoint, which corresponds to a file name.
Every possible endpoint corresponds to one and only one file in your mirror.
When you call `get`, TBA-Mirror just looks to see if there is a file at the
corresponding path. If so, it opens the file and gives you the content. If not,
it downloads the data from TBA.
