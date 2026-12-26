# Design Overview 

Each student in the program is taked with designing a weather balloon payload to
complete one of two possible projects: sun tracking and solar panel deployment.

In designing the program to be affordable, multiple payloads are
mounted on a single balloon and connected together such that the total weight is
less than 4 lb. This was achieved by having each student work with a 1 lb limit
to their payload designing a custom radiosonde and power system to provide power
and gps data to each payload, as well as taking care of balloon tracking. Each
balloon has space then for 3 student payloads with leftover space for the
radiosonde.

Our custom radiosonde is built on the LightAPRS 2.0, which beacons a user's
callsign and gps data on amateur radio. The location can then be found on
aprs.fi . 

Power is provided by two 18650 lithium polymer batteries in a 2s configuration.
A load sharing circuit is used so that the solar panels (used in the solar
panel deployer project) could charge simultaneously as the batteries discharge.
The power provided to student payloads was regulated down to 5v. 
