_ACE  = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-ace"
_BDFM = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-bdfm"
_G    = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-g"
_JZ   = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-jz"
_NQRW = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-nqrw"
_L    = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-l"
_NUM  = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs"
_SI   = "https://api-endpoint.mta.info/Dataservice/mtagtfsfeeds/nyct%2Fgtfs-si"

FEED_URLS = {
    "A": _ACE,  "C": _ACE,  "E": _ACE,  "H": _ACE,  "FS": _ACE,
    "B": _BDFM, "D": _BDFM, "F": _BDFM, "M": _BDFM,
    "G": _G,
    "J": _JZ,   "Z": _JZ,
    "N": _NQRW, "Q": _NQRW, "R": _NQRW, "W": _NQRW,
    "L": _L,
    "1": _NUM,  "2": _NUM,  "3": _NUM,  "4": _NUM,
    "5": _NUM,  "6": _NUM,  "7": _NUM,  "S": _NUM,
    "SI": _SI,
}

# Maps stop ID prefix → lines that stop there
# Used to select the correct stop ID for a given line
STOP_PREFIX_LINES = {
    "A": ["A", "C", "E", "H", "FS"],
    "D": ["B", "D", "F", "M"],
    "G": ["G"],
    "J": ["J", "Z"],
    "R": ["N", "Q", "R", "W"],
    "L": ["L"],
    "1": ["1", "2", "3", "4", "5", "6", "7", "S"],
    "S": ["SI"],
}

INPUT_CONTRACTIONS = {
    "square": "sq",
    "avenue": "av",
    "street": "st",
    "boulevard": "blvd",
    "parkway": "pkwy",
    "heights": "hts",
    "center": "ctr",
}

