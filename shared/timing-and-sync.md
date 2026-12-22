# Timing and synchronisation

Each device has its own clock. It names the recording folders and stamps every log entry with the date and time.

## The device clock runs on UTC

The device clock uses UTC, not local time, and doesn't change for summer time. Times in the logs look like this: `2026-11-26T11:56:48.614Z`. The `T` separates date and time; the `Z` means UTC.

To get Swiss time, add 1 hour in winter and 2 hours in summer. For example, `2026-11-26T11:56:48.614Z` is 12:56:48 in Bern.

## Set the clock before every study

The device clock can drift by a few seconds a day, more when it is much warmer or colder than room temperature. This comes from the clock crystal's specification; drift has not been measured on these devices. Set the clock before every study.

To set it, see [Set the clock](../devicetool/manual/set-the-clock.md). After the study, check how far the clock has drifted, as described in your device's After a study chapter.

If the clock is not set, the status light flashes red briefly after you turn the device on. The device still records, but its dates and times are wrong. Logs then show `utc=invalid_rtc` instead of a time.

## Times inside a recording

Times inside a recording are calculated by counting samples. Over a long recording this can differ from clock time. One test in December 2026 found differences of several seconds per hour.

If you need to align recordings with each other or with a camera, contact the maintainer before analysis.
