# Tracking Occupancies of indoor swimming pools in Munich

This is a small repo to keep track of the occupancies of indoor swimming pools 
managed by SWM in Munich, Germany. The official website is 
[here](https://www.swm.de/baeder/hallenbaeder-muenchen). 

The data is written to a PostgreSQL database every time the `main.py` file 
is run (which can be set up as a `cron` job).
