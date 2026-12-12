#! /usr/bin/env python3
# ! /usr/bin/env uv run  # available for uv-hosted projects

from datetime import datetime
import time


def get_reformatted_time(time_format: str) -> str:
    """
    This function converts a floating-point unix time value to one of the available formats used in the
    wmapi_import_packages_ai.py packages script. We realize that fine-tuning the output formats, such as removing the
    fractional microseconds, is desirable, but for now, this function supports the following output formats:
    webMethods log time format: '2026-12-06 09:57:37 CST' (yyyy-mm-dd hh:mm:ss tz)
    ISO-8601 format: '2026-12-06T09:57:37.040604-06:00' (UTC timestamp format)
    :param time_format: Unix timestamp floating point value
    :return: desired time format
    """
    if time_format == "wm_time_format":
        return time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime())
    elif time_format == "iso_8601_time_format":
        # return datetime.now().astimezone().isoformat()
        return datetime.now().fromtimestamp().astimezone().isoformat()
    else:
        return time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime())


def compare_reformatted_time(unix_timestamp: float, time_format: str) -> str:
    """
    This function converts a floating-point unix time value (often called a timestamp) to one of the formats
    available in the wmapi_import packages script as documented in the previous function. This function is a utility
    in case of perceived concerns about the two times logged as part of the primary script, wmapi_import_packages_ai.py,
    differing because they are calculated independently in the code.
    webMethods log time format: yyyy-mm-dd hh:mm:ss tz ISO-8601 format For now one can execute this function from
    iPython or other method like Pandas.
    :param unix_timestamp: Unix time floating point value; time_format: one of the available time formats documented in
    the example configuration file wm_api_example.cnf.example
    :return: unix_timestamp converted into the desired format
    """
    if time_format == "wm_time_format":
        return time.strftime("%Y-%m-%d %H:%M:%S %Z", time.localtime(unix_timestamp))
    elif time_format == "iso_8601_time_format":
        return datetime.fromtimestamp(unix_timestamp).astimezone().isoformat()
    else:
        return time.strftime("%Y-%m-%d %H:%M:%S %Z", unix_timestamp)
