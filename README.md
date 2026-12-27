# KiCad libraries

I'm learning KiCad and PCB design. When I can't find a footprint or symbol
for a part I bought, I try making one myself. I'm sharing those files here
so the next person has a starting point.

## Install in KiCad 10

1. Open **Plugin and Content Manager** in the KiCad project manager.
2. Click **Manage** and then **+** to add this repository URL.

   `https://github.com/kronborg6/kicad-libraries/releases/latest/download/repository.json`

3. Save, select **Kronborg KiCad Libraries** in the repository list, then open **Libraries**.
4. Click **Install** (or **Update** for an existing installation) and **Apply Pending Changes**.
5. In the Schematic Editor, press **A**, search for `ESP32-C6_SuperMini` and place the symbol from `PCM_Kronborg_Modules`.

The symbol points to `PCM_Kronborg_Modules:ESP32-C6_SuperMini`. If you changed
KiCad's default PCM prefix, select the footprint under your own library nickname.

For a one-time install, download the [package ZIP](https://github.com/kronborg6/kicad-libraries/releases/latest/download/kronborg-kicad-libraries.zip)
and choose **Install from File** in the same window. Leave the ZIP compressed.
Version 0.2.0 includes both the symbol and footprint.

## ESP32-C6 SuperMini

[Where I bought mine - Ardustore, ESP32-C6 Zigbee WiFi6 Udviklingsboard](https://ardustore.dk/produkt/esp32-c6-zigbee-wifi6-udviklingsboard)

| KiCad 10 file | Status |
| --- | --- |
| [Footprint](Kronborg_Modules.pretty/ESP32-C6_SuperMini.kicad_mod) | Draft. Physical fit unconfirmed. |
| [Schematic symbol](Symbol/Kronborg_Modules.kicad_sym) | 20 pins, numbered to match the footprint. |

### What I tested

With USB-C power, I used 3V3 (pin 13) and GND (pin 12) to power three small
LEDs. That test does not establish a current rating. The symbol treats 5V
(pin 11) as a power input, but I have not verified external power through
that pin or whether it can be used alongside USB. Check your board's power
circuit before connecting an external supply.

### Does yours match?

Sellers can use the same name for different boards, and a listing can
change over time. Here is what I drew in the footprint.

- Two rows of 10 through-hole pads
- 2.54 mm between adjacent pad centers in each row
- 15.24 mm between row centers
- Square pad marking pin 1

Before ordering a PCB, print the footprint at 100% scale with "fit to page"
turned off. Lay your module on the printout and check that both rows line
up. Check the USB connector orientation and compare each pin label with
your board, especially 5V, 3V3 and GND. If you use your own symbol, check
that its pin numbers match the footprint's pad numbers.

### Manual installation from source (alternative to PCM)

1. Download and extract this repository, or clone it.
2. Open **Preferences > Manage Footprint Libraries** in the PCB Editor.
3. Choose **Project Specific Libraries** for one project or **Global Libraries** for all projects.
4. Add the existing library folder named `Kronborg_Modules.pretty`. Keep the nickname `Kronborg_Modules`.
5. In **Preferences > Manage Symbol Libraries** in the Schematic Editor, add `Symbol/Kronborg_Modules.kicad_sym` with the same nickname.

## Optional crown logo

The little crown on the front silkscreen (`F.SilkS`) is my signature.
Feel free to keep it or remove it. You never need to put it on your PCB.

To remove it, open the ESP32-C6 SuperMini footprint in KiCad's Footprint
Editor. Click the crown between the two pad rows to select the entire `Kronborg_Logo`
group, press **Delete**, then save your copy.

## Found a difference?

Please open an issue with a link to your board and a photo or measurement
showing what differs. That helps me tell a mistake from a different revision.
Corrections are welcome, and I'd love to hear if a part fits your board too.

## License

You can use these parts in personal, private and commercial designs without
publishing your project or crediting me on your PCB. If you share the library
files themselves, keep the credit and license, and mark any changes.
See the [license and design exception](LICENSE) for details.
