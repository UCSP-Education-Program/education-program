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


## Student Payload Projects
Each student has the choice between a star tracker and a solar panel deployment
payload.


## Balloon and Radiosonde Design

Our goal altitude for the payloads is 30000 ft with the total payload weight of
4 lb. The balloons we use for this are the [HAB-TX-1000](https://weatherscientific.com/products/kaymont-hab-tx-1000-balloons). For
descent, we are using the [Rocketman 4ft High Altitude Balloon Parachutes](https://www.the-rocketman.com/products/high-altitude-balloon-parachutes?srsltid=AYCX9vK3sDbyXms-qpio1KiAxzvjbYS7cBLVc2CySQ8AIKr0tsDtiQsC&variant=42200331944030).
The ascent rate will then be approximately 5.83 m/s and the descent at 5.2 m/s.

We are attaching the balloon with 12 ft of braided fishing line (50 lb breaking
limit) to the top of the parachute while the bottom of the parachute is attached
to the payload harness by 25 ft of Dyneema cord. A ball-bearing swivel is
attached between the top of the parachute and the balloon line to avoid
tangling. 
