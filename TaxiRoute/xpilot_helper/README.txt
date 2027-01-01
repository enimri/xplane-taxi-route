Taxi Route helper for xPilot (VATSIM)
=====================================

With this helper, taxi clearances that VATSIM controllers send as text are
drawn by Taxi Route by themselves, the same way as on IVAO.

The helper is a small add-on for the xPilot 4 pilot client. It only listens:
it writes the radio and private text messages xPilot receives, and your
callsign, to TaxiRoute_messages.txt in its own folder, where Taxi Route reads
them. It sends nothing and changes nothing in xPilot.

Install
-------
Easiest: in X-Plane, Plugins > Taxi Route > Install the xPilot helper, then
restart xPilot.

By hand:
1. In xPilot, type .plugins and press Enter. The Plugins folder opens.
2. Copy TaxiRouteXpilot.dll into it (straight into Plugins, not a subfolder:
   xPilot only loads the DLLs directly in that folder).
3. Restart xPilot.

The Plugins folder is:
  Windows  %LOCALAPPDATA%\org.vatsim.xpilot\Plugins
  macOS    ~/Library/Application Support/org.vatsim.xpilot/Plugins
  Linux    ~/.local/share/org.vatsim.xpilot/Plugins

Remove
------
Delete TaxiRouteXpilot.dll and TaxiRoute_messages.txt from the Plugins folder
and restart xPilot.

Needs xPilot 4 (it has the plugin interface). Built with the xPilot plugin
SDK (MIT licence, https://github.com/xpilot-project/plugin-sdk).
