# Taxi Route: an X-Plane 12 plugin

![Taxi Route: ATC taxi clearances, drawn on the ground](docs/banner.jpg)

Pick or type the taxi clearance ATC gives you (VATSIM, IVAO or offline). The plugin draws the route on the ground and on the map:

- **Green dashes** show the taxi route.
- **The green line ends** where you must hold short. That includes runway crossings you were not cleared for, and the holding point at the end. Click **Cleared** when ATC lets you go on, and the line continues.
- **Amber bars** mark runway crossings you were cleared for.

![The clearance picker with its airport map](docs/picker-window.png)

The window also shows the next event, e.g. `RIGHT onto N7 in 240 m` or `HOLD SHORT RWY 07C/25C in 120 m`. It's a native C++ plugin for **Windows, macOS (Intel and Apple Silicon) and Linux**, and doesn't need FlyWithLua. The plugin sends nothing about you or your flight: it only downloads public data (the IVAO and VATSIM feeds for the ATIS and traffic, and the update check). You still read back and follow ATC yourself.

![A route at EDDF: N, N3, L to the holding point of runway 25C](docs/route-example.svg)

## Download and install

Get the latest version from the [Releases page](https://github.com/enimri/xplane-taxi-route/releases/latest).

| System | File | How |
|---|---|---|
| Windows | `TaxiRoute-x.y.z-Windows-Setup.exe` | Run it. It finds your X-Plane 12 folder by itself; check it, then click Install. |
| macOS | `TaxiRoute-x.y.z-macOS.pkg` | It isn't signed, so right-click it, choose **Open**, then **Open** again. It installs into every X-Plane 12 it finds. |
| Linux | `TaxiRoute-x.y.z-Linux.tar.gz` | `tar xzf TaxiRoute-*-Linux.tar.gz && cd TaxiRoute-*-Linux && ./install.sh` |
| Any (manual) | `TaxiRoute-x.y.z-all-platforms.zip` | Unzip it and copy the `TaxiRoute` folder into `X-Plane 12/Resources/plugins/`. |

Windows may show a SmartScreen warning because the installer isn't signed. Click **More info**, then **Run anyway**.

## Clearance examples

| You type | Meaning |
|---|---|
| `25C via N, N7, M` | taxi to the holding point of runway 25C via N, N7, M |
| `taxi to holding point runway 07R via L, cross runway 18` | cleared to cross 18 (amber bar) |
| `runway 18 via N L hold short runway 25C` | the green line ends short of 25C, then continues after ATC clears you |
| `07R at L5` | intersection departure from L5 |
| `via A B to stand V155` | arrival to a stand |
| `via N hold short L` | taxi via N and stop before L |
| `holding point runway two seven right via alpha, alpha ten whiskey` | spoken style also works (= 27R via A, A10W) |

Supported:
- Phonetic letters and numbers are understood, and names spoken in parts are joined (`N 7` → `N7`).
- Filler words such as "taxi", "holding point" and "and" are ignored.
- Unknown words are listed as warnings.
- If the cleared taxiways don't connect, the plugin adds at most 3 unnamed connectors and warns you. If more would be needed, it shows an error instead of guessing.

## In the sim

### Pick the clearance by clicking (no typing)

Open **Plugins → Taxi Route → Map and clearance**, or bind `taxiroute/toggle_picker` to a key or joystick button.
The window has one map and one panel. Zoom out past the airport and the map becomes the area map (SIDs, STARs, your
route and ATC); zoom back in on your airport and the airport map is there again, and the panel follows: the taxi
clearance steps when zoomed in, the SIDs and STARs when zoomed out.

Zoomed in on the airport, the window has two halves: guided steps on the left and an airport map on the right. The pink line at the top always tells you what to click next.

1. **Click the runway** ATC gave you. It turns pink. For an arrival, click **Stand...** and pick your stand from the list or from the yellow dots on the map.
2. **Click the taxiways in the order ATC said them**, either in the list or directly on the map. They are numbered `1. A`, `2. C1`.
   - Blue shows the taxiways near you, and after a pick, the ones that join it.
   - Clicking the last taxiway again removes it.
3. **Only if ATC said so:**
   - Click **Hold short...**, then the runway or taxiway to hold short of. It turns red.
   - Click **Cross runway...**, then the runway you're cleared to cross. It turns amber.
   - Both buttons switch off after one click.
   - **Hold point** lists the taxiways that lead onto the departure runway, the full length first.
     Click the one ATC gave you; clicking another replaces it.
   - Every part of the clearance is a button: click it to take just that part out.
4. The route redraws on every click, on the map and on the ground. **Undo** steps back, and **Reset** starts over.

### The airport map

The map shows the airport's pavement, its runways at their real width, the painted taxi lines (zoomed in), taxiway
names, stands, your route and the aircraft around you. How much pavement there is depends on the scenery:
some add-on airports draw theirs as 3D models, which leaves only runways and taxiways here.

- The mouse wheel zooms and dragging moves the map. Hover over a taxiway or an aircraft to see what it is.
- **Fit** shows the whole airport. **Follow me** keeps your aircraft in the middle until you drag the map.
- Aircraft are drawn from above in the shape of their type, at their real length and wingspan: yours in white,
  the ones on the network in cyan (dim when parked). When the map is zoomed out they stay large enough to see, and
  an A380 still looks bigger than a Cessna.
- **Heading up** turns the map the way you are facing; the red arrow then points north.
- **Wide map** hides the panel on the left, and puts your flight, ATIS, METAR and clearance on the map.
- **Mini map** opens a small map in the lower left corner, to keep open while taxiing. See below.
- While you taxi, a large banner at the top shows the next turn or stop: an arrow, the distance and the taxiway,
  with your clearance and how far is left below it.
  The mini map has it too.

### The mini map

A wide, game-style map in the colours of the airport map, with round corners and no window frame. It turns with you, with your aircraft in
white below the middle, and zooms out as you go faster. Your route is the pink line, red dots are stops, amber ones are runways you
are cleared to cross, and other aircraft are blue. The pink dot is the end of your route; it and the **N** for
north stay on the rim when they are further away. The rim fills with pink as the route gets done. Below are the next turn or stop and the taxiway you are on.

Drag it to move it, turn the wheel to zoom, pull its edges to make it larger, and click the **x** that appears under the mouse
to close it. It is also in the menu, and has the command `taxiroute/toggle_minimap`.

### The area map: SIDs, STARs, your route and ATC online

Zoom the map out (mouse wheel or **-**), or use the command `taxiroute/toggle_area_map`. It also works in the air,
where it shows your destination. Zoom in on your airport, or click **Fit airport**, to go back.

- **SIDs and STARs:** all of the airport's are listed, but the map stays clear until you pick one. Click a name
  to see that procedure with its fixes, altitude and speed limits; click it again, or **Clear**, to take it off.
  Limit the list to one runway, or to the runways **In use** when a live ATIS is known.
- **All SIDs** and **All STARs** draw every one at once, cyan and pink (your route is white). A click on a line then selects it, and
  another click on the same spot takes the next line there.
- **Route:** the route in the aircraft while you fly, or your SimBrief flight plan. Taxi Route reads X-Plane's own
  FMS and GPS, and the ToLiss Airbuses' autosave: switch *Autosave* on in the ISCS (*Startup/Situations*), and the
  route shows after the first save following take-off and follows your changes at each save after that. The buttons at the top switch between its airports, and the SID and STAR
  it uses are marked *(plan)*.
- **ATC online:** VATSIM and IVAO, or only the network you are connected to. Centres fill their sector, and
  airports get a dot: cyan approach, red tower, green ground, blue delivery, grey ATIS only. Hover for the
  frequencies. Updated every minute while the map is open.
- The wheel zooms, dragging moves. **Fit airport**, **Fit route**, **World** and **Follow me** set the view.

Procedures, sectors and coastlines come from the files X-Plane already has, including an updated navigation data
set in `Custom Data`; the AIRAC cycle is shown at the bottom. Turns are drawn as straight lines and radar
vectors as short stubs. **It is a picture for the simulator, not a chart to fly by.**

### Your SimBrief flight

Type your SimBrief Pilot ID (or username) under *Plugins → Taxi Route → Settings → SimBrief*, or click
**Set up SimBrief** on the map window. Taxi Route then loads your latest flight plan and shows it at the top:
callsign, aircraft, airports, planned runways and off-blocks time. Parked at the departure airport, it
pre-selects the planned runway; the runway in the aircraft's FMS and the live ATIS come first when they are
known, and you can always click another. A plan more than a day old is shown with its age and not used for
this. After landing, when you are not on a network, the flight's airline helps to pick a free stand.

Only the ID is sent, and only to simbrief.com. It is never put in bug reports or in *Copy settings*.

### Or type it

**Plugins → Taxi Route → Type clearance** (`taxiroute/toggle_window`). Type the clearance and press Enter or **Draw**.

**Clear** (or `taxiroute/clear`) removes the route in either window.

### Saved routes

Every clearance you actually taxied (not ones you only tried in the picker) is remembered for that airport.
Both windows show them as cyan **Saved** buttons, most used first: one click draws the route again, a
right-click forgets it. Up to 12 per airport, kept in `Output/preferences/TaxiRoute_routes.txt`.

### Live ATIS (IVAO / VATSIM)

When an airport is loaded, the plugin reads the public IVAO and VATSIM data feeds and shows the runways
in use from the airport's ATIS in both windows, for example *VATSIM ATIS K: departures 25C 18, landing 25L
25R*. ATIS departure runways are blue in the picker. If the ATIS names one departure runway, you are on the
ground and nothing is drawn yet, the picker selects it for you: add the taxiways ATC gives you, or click
another runway. "(assumed)" means the ATIS only named the landing runway.

**Controllers online.** Under the ATIS, the delivery, ground, tower, approach and departure controllers
online at the airport are listed with their frequency, for example *VATSIM online: EDDF_C_GND 121.855,
EDDF_C_TWR 118.780*, so you know whom to call. US airports are matched with and without the K ("JFK_GND").
Only callsigns and frequencies are shown.

**IVAO or VATSIM.** Choose under *Plugins → Taxi Route → Settings → Network*: **auto** (default) uses the network your
aircraft is connected to, found by its position in the feeds, and shows both until then; **IVAO only** or
**VATSIM only** always uses that one network's ATIS and traffic, so the other network's runways never get
mixed in. Each ATIS line says which network it comes from.

The feeds are read from `data.vatsim.net` and `api.ivao.aero` when an airport loads and every 3 minutes while
a Taxi Route window is open; nothing is sent. The text of each ATIS is different, so only runways that exist
at the airport in your scenery are read. Switch it off under *Plugins → Taxi Route → Settings → Live ATIS*.

### Taxi clearances sent as text (IVAO and VATSIM)

Controllers sometimes type the taxi clearance instead of saying it, for example *taxi to holding point
runway 12L via Z, L4, M, M1, hold short of runway 12L*. Taxi Route picks it up and draws the route by
itself, and says "Route drawn". It takes a text message when:

- it comes from delivery, ground, apron or tower at the airport you are on;
- it is a private message to you, or names your callsign, or names nobody and was sent on the frequency
  tuned on COM1 or COM2;
- it reads like a taxi clearance (taxi, continue or via, to a runway, holding point, stand or gate, or
  taxi ... hold short of a taxiway or runway);
- you are on the ground.

When the clearance stops at a hold short (*taxi Z, L4, M, hold short M1*), the next instruction
continues the drawn route from where you are, instead of starting again: *continue M1, holding point
12L* extends it to the runway, and you hear "Route continued". That happens when the message says
continue, comes while you are holding there, or carries on from a taxiway still ahead of you.

A message to another aircraft is left alone. If the route is wrong, use *Plugins → Taxi Route → Clear
route* and pick or type it.

- **IVAO:** works with the **Altitude** pilot client as it is. Altitude writes the text messages it
  receives to its log (`%APPDATA%\IVAO\Altitude\Logs`), and Taxi Route reads that file.
- **VATSIM:** works with **xPilot 4** and the small Taxi Route helper for it. Choose *Plugins → Taxi Route →
  Install the xPilot helper*, then restart xPilot (or copy `TaxiRoute/xpilot_helper/TaxiRouteXpilot.dll`
  straight into xPilot's `Plugins` folder yourself; type `.plugins` in xPilot to open it). The helper
  only listens: it writes the text messages xPilot receives to a file that Taxi Route reads.

Taxi Route only reads these files and sends nothing. Switch it off under *Plugins → Taxi Route → Settings
→ Draw taxi clearances sent as text*.

### Network traffic on the picker map

While the picker is open, aircraft on the ground at your airport on IVAO and VATSIM are drawn on its map as
small cyan aircraft with their callsign (and aircraft type when zoomed in): bright when taxiing, dim when
parked. Hover over one for its type, route, speed and network. Your own aircraft is recognised by its position and left out. The positions refresh every 30 seconds
(the networks themselves update about every 15) and the map shows how old they are, so treat them as a
heads-up, not a radar. Once your aircraft has been found on one network, only that network's feed is read for
traffic (about 1-2 MB every 30 s while the picker is open). Switch it off under *Plugins → Taxi Route → Settings →
IVAO / VATSIM traffic on the picker map*.

### Traffic on your route ahead

While you taxi a route, Taxi Route also reads the ground traffic every 15 seconds (only while on the ground with
a route drawn) and looks for network aircraft on your route up to 600 m ahead. The nearest one shows under the
guidance line, for example *TRAFFIC: QTR95E (A35K) stopped on B1, 300 m ahead*, and when it is within 500 m
you hear it once: "Traffic ahead on B1, stopped" (or "taxiing", or "coming towards you"). The follow-me car
waits 50 m behind it and drives on when it has moved. Positions from the networks are up to 15-30 seconds old
(moving aircraft are moved on along their heading for that time), so it is a heads-up: look out of the window.
It uses the same setting as the traffic on the picker map.

### METAR and TAF

The picker shows the airport's latest METAR (in white) and TAF (in grey, one line per change group) under the
live ATIS. They come from aviationweather.gov (NOAA), refreshed every 10 minutes while the picker or the main
window is open. Only the airport code is sent. Airports without a weather station show none. Switch it off under
*Settings → METAR and TAF*.

### Departure runway from the FMS (Zibo 737)

Flying the Zibo 737 (B737-800X), Taxi Route reads the departure runway you entered in the FMS (DEP/ARR page).
When nothing is drawn yet and you are on the ground at that airport, the picker pre-selects that runway, so you
only add the taxiways ATC gives you. It wins over the runway from the live ATIS; click another runway to change
it. ToLiSS Airbuses do not publish their FMS runway to other plugins, so for them the ATIS runway is used.

### Better Pushback

When you plan a pushback with Better Pushback, Taxi Route reads the plan as soon as the planner closes and
draws your route from where the tug will leave you, facing the way you will face, instead of from the stand. The
header says *Pushback planned (Better Pushback): the route starts where the tug leaves you.* The follow-me car
meets you there once the push is done.

### Taxi chart for AviTab

With AviTab installed, every route is also saved in AviTab's Charts app, folder *TaxiRoute*:

- *ICAO taxi route.png*: a north-up picture (runways, taxiways with their names, your route in green, hold-short
  and crossing points). It comes with its calibration file, so AviTab shows your aircraft moving on it, like a
  moving map.
- *ICAO taxi briefing.png*: the departure briefing. The clearance, the route, the hold points and crossings in
  order with their distances, the taxi distance and time at 15 kt, and the runway length from where you enter
  the runway (full length, or for an intersection departure how much is left and how much is behind you).

Open them again after a new route to see the new ones. Switch them off under *Settings → Taxi chart for AviTab*.

### On the centreline

The route is found on the scenery's ATC taxi network, which is often drawn a few metres beside the
taxiway's centreline. The green dashes (and the follow-me car) are moved onto the airport's own centreline
where it runs alongside: its green centreline lights, or else the painted yellow centreline, curves
included. Where the scenery has neither near the route, the dashes stay on the network line.

The network also turns at sharp corners, where the real line curves from one taxiway into the next. The
route therefore takes the painted curve at each turn, so the greens, the follow-me car, the maps and the distances all
go the way the yellow line does. A corner without a painted curve is rounded off a little.

### Follow the greens

By default only the next 300 m or so of the green line is lit, and it lights up further as you move, like the
follow-the-greens systems at large hubs. At a hold short the line always ends, with this setting on or off,
until you are cleared (see *Hold-short warnings*). While the follow-me car leads you, the line ends at the car. Switch it off under *Plugins → Taxi Route → Settings → Follow the greens* to see
the whole route at once (the map always shows all of it).
- Log lines start with `TaxiRoute:` in `Log.txt`.

### After landing (arrival mode)

Once you have left the runway, the picker opens on the stand list and says which runway you landed on
(not while you are still on it, and not if you have already drawn a route). Click your stand (list or the yellow dots on the map). Without taxiways the shortest
route is drawn; add the ones ATC gives you and the route follows them. Turn it off under
*Plugins → Taxi Route → Settings → Open stand picker after landing*.

**Free stand suggestion.** It also picks a free stand that fits your aircraft and draws the route to it, so
you have something to request (or to follow) before ATC assigns one. It uses the stand data of the scenery
(size class A-F, the aircraft kinds a stand is for, airline, cargo, general aviation or military) and the
nearest one by taxi distance wins. A wide-body gate for a narrow-body, another airline's gate, a cargo apron
for a passenger flight, hangars and GA ramps for airliners all count against a stand. Your size comes from
the aircraft's maximum take-off mass, and its kind (jet, turboprop, piston, helicopter) from its engines.
On IVAO or VATSIM, stands where a network aircraft is parked are skipped and shown red on the map (the
suggestion is refreshed with each traffic update), and when your callsign is an airline's (BAW123), that
airline's gates are preferred. The suggested stand is ringed blue and marked *(free)* in the list; click
another stand to use that instead, or add the taxiways ATC gives you. Switch it off under
*Plugins → Taxi Route → Settings → Suggest a free stand that fits*.

### Hold-short warnings

Approaching a hold-short point or the runway holding point, a banner at the top of the screen counts down
the distance (amber). If you are too fast to stop gently before it, it turns red and
says **SLOW DOWN**; if you roll past it without stopping it blinks **STOP! You passed ...**. Once you
have stopped there, it goes quiet: what happens next is up to ATC. Switch it off under
*Plugins → Taxi Route → Settings → Hold-short warnings*. The plugin never speaks: everything is on the screen.

**When ATC clears you on**, click **Cleared** in the banner on the map or below the mini map, or bind `taxiroute/cleared` to a key
(it is in the menu too). The green line then continues past the stop and its warnings end. The button appears
within 300 m of the stop, so you can also use it before you get there. Each click clears one stop. If you
stop there and move on without clicking, the line continues once you are past it.

### Wrong turn

If you leave the drawn route, the banner and the mini map say **Off the route**. Click **New route** (or bind
`taxiroute/new_route`) for a route from where you are, using the taxiways of your clearance that were still
ahead. It avoids turning you round, and says so when that is the only way. It is not what ATC cleared: tell
them, and check it with them. Stops you had cleared have to be cleared again.

### Progressive taxi ("continue via ...")

ATC often clears you in parts: "taxi via A, hold short B" and later "continue via B, C". When the next part
comes, click **Continue from here** (in the picker, the menu, or bind the `taxiroute/continue` command to a
key). The destination stays, the taxiway you are on becomes the first pick, and you click the new taxiways.

### Follow-me car

With a route drawn, a car from X-Plane's own library (nothing extra to install) drives 70-120 m ahead of
your aircraft's centre along the green line, steering through corners in curves like a real car. Choose the
look under *Plugins → Taxi Route → Settings*: the **checkered FOLLOW-ME car** (default) or the **pickup with a FOLLOW ME roof sign**.
X-Plane only has the checkered car as a still model, so the first time it is needed the plugin makes an
animated copy of it from your own X-Plane install (in `Output/caches/TaxiRoute`): its wheels roll and the
front ones steer, and at night its head- and taillight lenses glow and the roof-bar lamps flash. Leaving a stand, it waits until your pushback is
complete (any tug: BetterPushback, X-Plane's own or another), then the route is re-planned from where the
tug left you and the car meets you there; taxi straight out forwards and it comes as soon as you move.
It does not just appear: it starts a few hundred metres away on the taxiways (never on or across a runway),
drives over, turns onto your route at a junction ahead and waits there for you. On a long taxiway with no
side taxiways it comes towards you along your own taxiway, beside the centreline, makes a U-turn in front of
you and leads from there (if you start taxiing early, it turns round sooner). Only where neither fits does it
appear ahead of you. It slows for turns, and waits before taxiway hold-short lines until
you have stopped and move off again. Like a real follow-me car it never goes onto a runway: before a runway
(one to hold short of, one you are cleared to cross, or the holding point at the end) it pulls over to the
right short of the stop bar. Once you have crossed and are clear of the runway, it comes in again from the
taxiways on the other side and leads on. At the end it drives off once you have stopped. Switch it off under *Plugins → Taxi Route → Settings → Follow-me car*.

### Settings

*Plugins → Taxi Route → Settings...* opens one window with every option, in groups: the route on the
ground, IVAO / VATSIM (live ATIS, traffic, which network), warnings, after landing, the
follow-me car and its look, and the usage counter. Click an option to switch it; each has a line on what it
does. The Taxi Route menu itself keeps only the windows and actions. You can also give a key or button to
the command `taxiroute/settings`.

At the bottom: **Copy settings** puts them on the clipboard as a short list, to paste into a bug report or a
message. **Reset to defaults** (click it twice) sets every option back to how Taxi Route comes; the usage
counter is left as you set it.

Settings are saved at once, in `Output/preferences/TaxiRoute.prf`.

## Usage counter (optional, off by default)

*Plugins > Taxi Route > Settings > Count me as a user* helps show how many pilots use Taxi Route,
including those who update from inside X-Plane (downloads miss them). When it is on, the plugin sends this
once a day, and only this: a random ID made on your computer the moment you switched it on, the Taxi Route
version and your system (Windows, macOS or Linux). No name, no IP address is stored, no position and nothing
about your flights. Switch it off and the plugin forgets the ID; switch it on again and it makes a new one.

## Report a bug

*Plugins > Taxi Route > Report a bug* puts a bug report on your clipboard and opens the
[bug form](https://github.com/enimri/xplane-taxi-route/issues/new?template=bug_report.yml) in your browser with the
versions filled in: click in the first box, press Ctrl+V (Cmd+V on a Mac), and say what happened (a free GitHub
account is needed). A copy is saved in `X-Plane 12/Output/TaxiRoute_bug_report.txt`. Do it right after the
problem, before restarting X-Plane, so the report has that flight in it.

The report holds the Taxi Route and X-Plane versions, your system, graphics card, aircraft type, airport,
clearance, route and Taxi Route settings, and Taxi Route's own lines from X-Plane's `Log.txt`. Lines of
other plugins are left out, and your user name is removed from folder paths. You see all of it in the form
before you send it. Bug reports are public on GitHub. The plugin sends nothing by itself.

## Updates

**Skunkcrafts Updater.** Taxi Route ships with a `skunkcrafts_updater.cfg`, so
[Skunkcrafts Updater](https://forums.x-plane.org/files/file/88498-skunkcrafts-updater/) finds it in
`Resources/plugins/TaxiRoute` like any other add-on: click **Check**, then **Update**. Installed v0.1.x by hand?
Install v0.2.0 once (installer or zip), and from then on the updater takes care of it.

**In the sim.** *Plugins > Taxi Route > What's new / update* opens a window with the installed version, the
changelog, and whether a newer version is out. When one is, it shows that version's notes and an
**Update to vX now** button: the plugin downloads only the files that changed (the same file list Skunkcrafts
Updater uses), checks every file's CRC32, and only then swaps them in. If anything fails, nothing is
changed. Restart X-Plane (or *Developer > Reload plugins*) to load the new version. After an update, the
window opens once by itself to show what's new.

When X-Plane starts, the plugin reads the published version number once; a line in the Taxi Route windows
and the menu tell you when an update is out. Only public files of this project on GitHub are downloaded;
nothing about you or your flight is sent.

## Licence

Taxi Route is free to download and use. It may not be sold or redistributed, and may not be modified or
reverse engineered; see [LICENSE.txt](LICENSE.txt). Share the link to this page instead of the files.
The X-Plane SDK parts keep their own licence (`XPLM-SDK-license.txt` in the plugin folder).
